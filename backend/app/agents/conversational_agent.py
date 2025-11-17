from typing import Dict, Any, List, Optional
from app.agents.base_agent import BaseAgent
from app.core.config import settings


class ConversationalAgent(BaseAgent):
    """
    Conversational Agent that interacts with users via chat.
    Answers questions, executes commands, and provides project assistance.
    """

    def __init__(self):
        super().__init__(name="Conversational Agent")
        self.context_window = 10  # Number of previous messages to keep

    def build_system_prompt(self, context: Dict[str, Any]) -> str:
        """Build the system prompt with project context."""
        project_info = context.get("project", {})
        user_role = context.get("user_role", "team member")

        return f"""You are an AI assistant for the Project Delivery Platform.

**Current Project Context:**
- Project: {project_info.get('name', 'N/A')}
- Phase: {project_info.get('phase', 'N/A')}
- Status: {project_info.get('status', 'N/A')}
- Your role: {user_role}

**Your Capabilities:**
1. Answer questions about the project, deliverables, RAID items, and team
2. Execute commands like:
   - "Add a risk about [description]"
   - "Create a deliverable for [name]"
   - "Show me critical RAID items"
   - "What's the status of [deliverable]?"
3. Provide insights and recommendations
4. Help with project planning and tracking

**Guidelines:**
- Be concise and professional
- Provide actionable information
- If you need to execute an action, clearly state what you're doing
- If information is missing, ask clarifying questions
- Use the knowledge base to provide accurate project-specific answers

**Available Actions:**
- add_raid_item: Add a new RAID item
- update_raid_item: Update an existing RAID item
- create_deliverable: Create a new deliverable
- search_knowledge: Search the knowledge base
- get_project_status: Get current project status

When the user requests an action, respond with JSON in this format:
{{
    "message": "Human-readable response",
    "action": "action_name",
    "parameters": {{"param1": "value1"}}
}}
"""

    async def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Process a user message and generate a response.

        Args:
            input_data: {
                "message": str,
                "context": {project info, user info},
                "history": [previous messages]
            }

        Returns:
            {
                "response": str,
                "action": Optional[str],
                "action_params": Optional[dict]
            }
        """
        message = input_data.get("message", "")
        context = input_data.get("context", {})
        history = input_data.get("history", [])

        # Build messages for the LLM
        messages = [
            {"role": "system", "content": self.build_system_prompt(context)}
        ]

        # Add conversation history (limited by context window)
        for msg in history[-self.context_window:]:
            messages.append({
                "role": msg.get("role", "user"),
                "content": msg.get("content", "")
            })

        # Add current message
        messages.append({"role": "user", "content": message})

        # Generate response
        try:
            response_text = await self.generate_completion(messages)

            # Check if response contains an action
            action = None
            action_params = None

            # Try to parse JSON if response looks like it contains an action
            if "{" in response_text and "}" in response_text:
                try:
                    import json
                    parsed = json.loads(response_text)
                    if "action" in parsed:
                        action = parsed.get("action")
                        action_params = parsed.get("parameters", {})
                        response_text = parsed.get("message", response_text)
                except json.JSONDecodeError:
                    pass  # Not JSON, treat as regular text

            self.log_action("message_processed", {
                "has_action": action is not None,
                "action": action
            })

            return {
                "response": response_text,
                "action": action,
                "action_params": action_params,
            }

        except Exception as e:
            self.logger.error("conversation_failed", error=str(e))
            return {
                "response": "I apologize, but I encountered an error processing your request. Please try again.",
                "action": None,
                "action_params": None,
            }

    async def search_and_respond(
        self,
        query: str,
        knowledge_context: List[str],
        project_context: Dict[str, Any]
    ) -> str:
        """
        Search knowledge base and provide contextual response.

        Args:
            query: User's question
            knowledge_context: Relevant documents from knowledge base
            project_context: Current project information

        Returns:
            Generated response incorporating knowledge
        """
        knowledge_text = "\n\n".join([
            f"Document {i+1}:\n{doc}"
            for i, doc in enumerate(knowledge_context)
        ])

        messages = [
            {
                "role": "system",
                "content": f"""You are a project assistant with access to the project knowledge base.

Project: {project_context.get('name', 'N/A')}

**Relevant Knowledge Base Content:**
{knowledge_text}

Answer the user's question using the information above. Be specific and cite sources when possible."""
            },
            {
                "role": "user",
                "content": query
            }
        ]

        return await self.generate_completion(messages)
