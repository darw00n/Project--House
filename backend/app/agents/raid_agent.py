from typing import Dict, Any, List
from app.agents.base_agent import BaseAgent
from app.core.config import settings


class RAIDAgent(BaseAgent):
    """
    RAID Log Agent that monitors project communications and identifies
    Risks, Assumptions, Issues, and Dependencies.
    """

    def __init__(self):
        super().__init__(name="RAID Log Agent")
        self.confidence_threshold = settings.RAID_AGENT_CONFIDENCE_THRESHOLD

    def build_system_prompt(self, context: Dict[str, Any]) -> str:
        """Build the system prompt for RAID analysis."""
        return """You are a RAID (Risks, Assumptions, Issues, Dependencies) analysis expert.

**Your Role:**
Analyze project communications (meeting transcripts, chat logs, emails) and identify:

1. **Risks**: Potential future problems that could impact the project
   - Examples: "We might face delays if the vendor doesn't deliver on time"
   - Indicators: "might", "could", "risk of", "potential problem"

2. **Assumptions**: Things being taken for granted that need validation
   - Examples: "We're assuming the client will provide access next week"
   - Indicators: "assuming", "expecting", "should be", "probably"

3. **Issues**: Current problems that need immediate attention
   - Examples: "The database migration failed this morning"
   - Indicators: "problem", "error", "failed", "broken", "not working"

4. **Dependencies**: External factors the project relies on
   - Examples: "We need the API documentation from the third-party vendor"
   - Indicators: "waiting for", "depends on", "need from", "blocked by"

**Output Format:**
For each identified RAID item, provide:
```json
{
    "items": [
        {
            "type": "risk|assumption|issue|dependency",
            "title": "Short, clear title (max 100 chars)",
            "description": "Detailed description with context",
            "severity": "low|medium|high|critical",
            "confidence": 0.0-1.0,
            "source_reference": "Exact quote or excerpt from source",
            "suggested_owner": "Role or person name if mentioned",
            "mitigation": "Suggested action or mitigation (if applicable)"
        }
    ]
}
```

**Analysis Guidelines:**
- Only flag items with confidence >= 0.7
- Avoid duplicates - check if similar items exist
- Consider context and project phase
- Be specific in titles and descriptions
- Assess severity based on potential impact
- Include exact quotes for traceability
"""

    async def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Analyze content and extract RAID items.

        Args:
            input_data: {
                "content": str (transcript, chat log, etc.),
                "source": str (source identifier),
                "project_context": dict,
                "existing_raid_items": list (to avoid duplicates)
            }

        Returns:
            {
                "items": [list of identified RAID items],
                "summary": str
            }
        """
        content = input_data.get("content", "")
        source = input_data.get("source", "Unknown")
        project_context = input_data.get("project_context", {})
        existing_items = input_data.get("existing_raid_items", [])

        if not content:
            return {"items": [], "summary": "No content to analyze"}

        # Build context about existing RAID items
        existing_items_text = "\n".join([
            f"- {item.get('type')}: {item.get('title')}"
            for item in existing_items[:10]  # Limit to avoid token overflow
        ])

        messages = [
            {
                "role": "system",
                "content": self.build_system_prompt(project_context)
            },
            {
                "role": "user",
                "content": f"""Analyze the following content for RAID items:

**Source:** {source}
**Project:** {project_context.get('name', 'N/A')}
**Phase:** {project_context.get('phase', 'N/A')}

**Existing RAID Items (avoid duplicates):**
{existing_items_text or "None"}

**Content to Analyze:**
{content}

Identify all RAID items and return them in JSON format."""
            }
        ]

        try:
            response = await self.generate_structured_output(messages)

            items = response.get("items", [])

            # Filter by confidence threshold
            filtered_items = [
                item for item in items
                if item.get("confidence", 0) >= self.confidence_threshold
            ]

            self.log_action("raid_analysis_complete", {
                "source": source,
                "items_found": len(filtered_items),
                "items_filtered": len(items) - len(filtered_items)
            })

            summary = self._generate_summary(filtered_items)

            return {
                "items": filtered_items,
                "summary": summary,
                "source": source
            }

        except Exception as e:
            self.logger.error("raid_analysis_failed", error=str(e))
            return {
                "items": [],
                "summary": f"Analysis failed: {str(e)}"
            }

    def _generate_summary(self, items: List[Dict[str, Any]]) -> str:
        """Generate a summary of identified RAID items."""
        if not items:
            return "No RAID items identified."

        counts = {
            "risk": len([i for i in items if i.get("type") == "risk"]),
            "assumption": len([i for i in items if i.get("type") == "assumption"]),
            "issue": len([i for i in items if i.get("type") == "issue"]),
            "dependency": len([i for i in items if i.get("type") == "dependency"]),
        }

        critical_count = len([i for i in items if i.get("severity") == "critical"])

        summary_parts = []
        for raid_type, count in counts.items():
            if count > 0:
                summary_parts.append(f"{count} {raid_type}{'s' if count > 1 else ''}")

        summary = f"Identified {', '.join(summary_parts)}."

        if critical_count > 0:
            summary += f" ⚠️ {critical_count} critical item{'s' if critical_count > 1 else ''} require immediate attention."

        return summary

    async def assess_raid_item_closure(
        self,
        raid_item: Dict[str, Any],
        recent_updates: List[str]
    ) -> Dict[str, Any]:
        """
        Assess whether a RAID item can be closed based on recent updates.

        Args:
            raid_item: The RAID item to assess
            recent_updates: Recent project updates/communications

        Returns:
            {
                "can_close": bool,
                "reason": str,
                "confidence": float
            }
        """
        updates_text = "\n".join(recent_updates)

        messages = [
            {
                "role": "system",
                "content": """You are assessing whether a RAID item can be closed.

Analyze the recent project updates and determine if the RAID item has been:
- Resolved (for issues)
- Mitigated (for risks)
- Validated (for assumptions)
- Fulfilled (for dependencies)

Return JSON:
{
    "can_close": true/false,
    "reason": "explanation",
    "confidence": 0.0-1.0
}"""
            },
            {
                "role": "user",
                "content": f"""**RAID Item:**
Type: {raid_item.get('type')}
Title: {raid_item.get('title')}
Description: {raid_item.get('description')}

**Recent Updates:**
{updates_text}

Can this RAID item be closed?"""
            }
        ]

        try:
            response = await self.generate_structured_output(messages)
            return response
        except Exception as e:
            self.logger.error("closure_assessment_failed", error=str(e))
            return {
                "can_close": False,
                "reason": f"Assessment failed: {str(e)}",
                "confidence": 0.0
            }
