from typing import Dict, Any, List
from app.agents.base_agent import BaseAgent


class OnboardingAgent(BaseAgent):
    """
    Onboarding Agent that creates personalized onboarding journeys
    for new team members with interactive AI guidance.
    """

    def __init__(self):
        super().__init__(name="Onboarding Agent")

    def build_system_prompt(self, context: Dict[str, Any]) -> str:
        """Build system prompt for onboarding content generation."""
        return """You are an onboarding specialist for project teams.

**Your Role:**
Create comprehensive, personalized onboarding journeys that help new team members:
1. Understand project context and goals
2. Learn their role and responsibilities
3. Meet the team and understand structure
4. Access tools and resources
5. Complete initial tasks and milestones

**Onboarding Step Structure:**
Each step should include:
- Title: Clear, welcoming (e.g., "Welcome to the Team!")
- Description: What this step covers
- Content: Detailed information, instructions, or resources
- Interactive elements: Questions, tasks, or checkpoints
- Estimated time: How long this step takes
- Resources: Links, documents, contacts

**Step Types:**
1. **Introduction**: Project overview, vision, objectives
2. **Role Clarification**: Responsibilities, expectations, success metrics
3. **Team Introduction**: Who's who, communication channels
4. **Tools & Access**: Required tools, access requests, setup guides
5. **Knowledge Transfer**: Key documents, processes, standards
6. **First Tasks**: Initial assignments to get started
7. **Check-in**: Progress review, questions, feedback

**Tone:**
- Warm and welcoming
- Clear and structured
- Supportive and encouraging
- Professional yet friendly

**Output Format:**
```json
{
    "steps": [
        {
            "order": 1,
            "title": "Step title",
            "description": "Brief description",
            "content": "Detailed content with formatting",
            "interactive_elements": [
                {
                    "type": "task|question|checkpoint",
                    "content": "Element content",
                    "required": true/false
                }
            ],
            "resources": [
                {
                    "title": "Resource name",
                    "type": "document|link|contact",
                    "url": "URL or identifier"
                }
            ],
            "estimated_minutes": 15
        }
    ],
    "total_estimated_hours": 4.5,
    "welcome_message": "Personalized welcome message"
}
```
"""

    async def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate onboarding journey for a new team member.

        Args:
            input_data: {
                "team_member": dict (name, role, experience_level),
                "project_context": dict,
                "focus_areas": list (optional areas to emphasize),
                "knowledge_base_docs": list (optional relevant documents)
            }

        Returns:
            {
                "onboarding_plan": dict,
                "estimated_completion_time": str
            }
        """
        team_member = input_data.get("team_member", {})
        project_context = input_data.get("project_context", {})
        focus_areas = input_data.get("focus_areas", [])
        kb_docs = input_data.get("knowledge_base_docs", [])

        # Build knowledge base summary
        kb_summary = ""
        if kb_docs:
            kb_summary = "\n**Available Knowledge Base Documents:**\n"
            kb_summary += "\n".join([f"- {doc.get('title', 'Document')}" for doc in kb_docs[:10]])

        focus_text = ""
        if focus_areas:
            focus_text = f"\n**Special Focus Areas:** {', '.join(focus_areas)}"

        messages = [
            {
                "role": "system",
                "content": self.build_system_prompt(project_context)
            },
            {
                "role": "user",
                "content": f"""Create a comprehensive onboarding journey:

**New Team Member:**
- Name: {team_member.get('name', 'N/A')}
- Role: {team_member.get('role', 'N/A')}
- Experience Level: {team_member.get('experience_level', 'intermediate')}

**Project:**
- Name: {project_context.get('name', 'N/A')}
- Phase: {project_context.get('phase', 'N/A')}
- Methodology: {project_context.get('methodology', 'N/A')}
- Team Size: {project_context.get('team_size', 'N/A')}
{focus_text}
{kb_summary}

Generate a personalized onboarding journey in JSON format."""
            }
        ]

        try:
            onboarding_plan = await self.generate_structured_output(messages)

            estimated_time = self._calculate_estimated_time(onboarding_plan)

            self.log_action("onboarding_created", {
                "role": team_member.get('role'),
                "steps": len(onboarding_plan.get('steps', [])),
                "estimated_hours": estimated_time
            })

            return {
                "onboarding_plan": onboarding_plan,
                "estimated_completion_time": f"{estimated_time} hours"
            }

        except Exception as e:
            self.logger.error("onboarding_generation_failed", error=str(e))
            # Return a basic fallback onboarding plan
            return {
                "onboarding_plan": self._get_fallback_plan(team_member, project_context),
                "estimated_completion_time": "4-6 hours"
            }

    def _calculate_estimated_time(self, plan: Dict[str, Any]) -> float:
        """Calculate total estimated time for onboarding."""
        total_minutes = sum(
            step.get("estimated_minutes", 30)
            for step in plan.get("steps", [])
        )
        return round(total_minutes / 60, 1)

    def _get_fallback_plan(
        self,
        team_member: Dict[str, Any],
        project_context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Generate a basic fallback onboarding plan."""
        role = team_member.get('role', 'Team Member')
        project_name = project_context.get('name', 'the project')

        return {
            "steps": [
                {
                    "order": 1,
                    "title": f"Welcome to {project_name}!",
                    "description": "Introduction to the project and team",
                    "content": f"Welcome! We're excited to have you join as a {role}.",
                    "interactive_elements": [],
                    "resources": [],
                    "estimated_minutes": 30
                },
                {
                    "order": 2,
                    "title": "Your Role and Responsibilities",
                    "description": "Understanding your role in the project",
                    "content": f"As a {role}, you'll be working on various aspects of the project.",
                    "interactive_elements": [],
                    "resources": [],
                    "estimated_minutes": 45
                },
                {
                    "order": 3,
                    "title": "Meet the Team",
                    "description": "Get to know your colleagues",
                    "content": "Learn about team structure and key contacts.",
                    "interactive_elements": [],
                    "resources": [],
                    "estimated_minutes": 30
                },
                {
                    "order": 4,
                    "title": "Tools and Access",
                    "description": "Set up your development environment",
                    "content": "Access to tools and systems you'll need.",
                    "interactive_elements": [],
                    "resources": [],
                    "estimated_minutes": 60
                },
                {
                    "order": 5,
                    "title": "First Tasks",
                    "description": "Get started with initial assignments",
                    "content": "Your first tasks to help you get up to speed.",
                    "interactive_elements": [],
                    "resources": [],
                    "estimated_minutes": 90
                }
            ],
            "total_estimated_hours": 4.25,
            "welcome_message": f"Welcome to {project_name}! We're here to support you."
        }

    async def generate_step_interaction(
        self,
        step: Dict[str, Any],
        user_input: str,
        context: Dict[str, Any]
    ) -> str:
        """
        Generate interactive response during onboarding.

        Args:
            step: Current onboarding step
            user_input: User's question or response
            context: Onboarding and project context

        Returns:
            AI-generated response
        """
        messages = [
            {
                "role": "system",
                "content": f"""You are guiding a new team member through onboarding.

**Current Step:** {step.get('title')}
**Step Content:** {step.get('content', '')[:500]}

Be helpful, encouraging, and specific. Answer questions clearly and guide them through the onboarding process."""
            },
            {
                "role": "user",
                "content": user_input
            }
        ]

        try:
            response = await self.generate_completion(messages)
            return response
        except Exception as e:
            self.logger.error("step_interaction_failed", error=str(e))
            return "I apologize, but I encountered an issue. Please try again or reach out to your team lead for assistance."

    async def assess_completion(
        self,
        onboarding_session: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Assess if onboarding is complete and provide feedback.

        Args:
            onboarding_session: Session with step completions

        Returns:
            {
                "is_complete": bool,
                "completion_percentage": float,
                "feedback": str,
                "recommendations": list
            }
        """
        steps = onboarding_session.get("steps", [])
        completed_steps = [s for s in steps if s.get("completed", False)]

        completion_percentage = (len(completed_steps) / len(steps) * 100) if steps else 0

        is_complete = completion_percentage >= 90

        # Generate feedback
        if is_complete:
            feedback = "Congratulations! You've completed your onboarding. You're ready to start contributing to the project."
        elif completion_percentage >= 50:
            feedback = "You're making great progress! Keep going to complete your onboarding."
        else:
            feedback = "You're off to a good start! Continue through the onboarding steps at your own pace."

        # Identify incomplete critical steps
        incomplete_critical = [
            s.get("title") for s in steps
            if not s.get("completed", False) and s.get("required", True)
        ]

        recommendations = []
        if incomplete_critical:
            recommendations.append(f"Complete these important steps: {', '.join(incomplete_critical[:3])}")

        return {
            "is_complete": is_complete,
            "completion_percentage": completion_percentage,
            "feedback": feedback,
            "recommendations": recommendations
        }
