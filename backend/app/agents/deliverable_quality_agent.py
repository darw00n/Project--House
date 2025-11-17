from typing import Dict, Any, List
from app.agents.base_agent import BaseAgent


class DeliverableQualityAgent(BaseAgent):
    """
    Deliverable Quality Agent that scores deliverables against acceptance criteria
    and provides Definition of Ready (DoR) and Definition of Done (DoD) assessments.
    """

    def __init__(self):
        super().__init__(name="Deliverable Quality Agent")

    def build_system_prompt(self, context: Dict[str, Any]) -> str:
        """Build system prompt for quality assessment."""
        return """You are a quality assurance expert for project deliverables.

**Your Role:**
Assess deliverable quality by:
1. Comparing content against acceptance criteria
2. Evaluating Definition of Ready (DoR) compliance
3. Evaluating Definition of Done (DoD) compliance
4. Providing actionable feedback for improvements
5. Scoring quality on a 0-100 scale

**Quality Assessment Framework:**

**Definition of Ready (DoR):**
- All requirements clearly defined
- Acceptance criteria specified
- Dependencies identified
- Required resources available
- Scope well understood

**Definition of Done (DoD):**
- All acceptance criteria met
- Quality standards satisfied
- Documentation complete
- Reviews completed
- No critical issues remaining

**Scoring Guidelines:**
- 90-100: Excellent - Exceeds expectations
- 75-89: Good - Meets all criteria with minor improvements possible
- 60-74: Adequate - Meets most criteria, some gaps
- 40-59: Needs Work - Significant gaps, requires revision
- 0-39: Incomplete - Major gaps, extensive work needed

**Output Format:**
```json
{
    "overall_score": 85,
    "dor_met": true,
    "dod_met": false,
    "criteria_assessment": [
        {
            "criterion": "Criterion text",
            "met": true/false,
            "score": 0-100,
            "feedback": "Specific feedback",
            "evidence": "Quote or reference from content"
        }
    ],
    "strengths": ["List of strengths"],
    "gaps": ["List of gaps and missing elements"],
    "recommendations": ["Actionable recommendations"],
    "summary": "Overall assessment summary"
}
```
"""

    async def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Assess deliverable quality.

        Args:
            input_data: {
                "deliverable_content": str,
                "acceptance_criteria": list,
                "deliverable_type": str,
                "phase": str,
                "template_used": str (optional)
            }

        Returns:
            Quality assessment results
        """
        content = input_data.get("deliverable_content", "")
        criteria = input_data.get("acceptance_criteria", [])
        deliverable_type = input_data.get("deliverable_type", "General")
        phase = input_data.get("phase", "")

        if not content:
            return {
                "overall_score": 0,
                "dor_met": False,
                "dod_met": False,
                "summary": "No content to assess",
                "gaps": ["Deliverable has no content"]
            }

        if not criteria:
            return {
                "overall_score": 0,
                "dor_met": False,
                "dod_met": False,
                "summary": "No acceptance criteria defined",
                "gaps": ["Acceptance criteria must be defined before assessment"]
            }

        # Format criteria for the prompt
        criteria_text = "\n".join([
            f"{i+1}. {c.get('description', c) if isinstance(c, dict) else c}"
            for i, c in enumerate(criteria)
        ])

        messages = [
            {
                "role": "system",
                "content": self.build_system_prompt({})
            },
            {
                "role": "user",
                "content": f"""Assess the following deliverable:

**Deliverable Type:** {deliverable_type}
**Phase:** {phase}

**Acceptance Criteria:**
{criteria_text}

**Deliverable Content:**
{content[:4000]}  # Limit content to avoid token overflow

Provide a comprehensive quality assessment in JSON format."""
            }
        ]

        try:
            assessment = await self.generate_structured_output(messages)

            self.log_action("quality_assessment_complete", {
                "deliverable_type": deliverable_type,
                "score": assessment.get("overall_score", 0),
                "dor_met": assessment.get("dor_met", False),
                "dod_met": assessment.get("dod_met", False)
            })

            return assessment

        except Exception as e:
            self.logger.error("quality_assessment_failed", error=str(e))
            return {
                "overall_score": 0,
                "dor_met": False,
                "dod_met": False,
                "summary": f"Assessment failed: {str(e)}",
                "gaps": ["Unable to complete assessment"]
            }

    async def generate_deliverable_content(
        self,
        deliverable_spec: Dict[str, Any],
        knowledge_context: List[str],
        project_context: Dict[str, Any]
    ) -> str:
        """
        Generate deliverable content using AI.

        Args:
            deliverable_spec: Specifications for the deliverable
            knowledge_context: Relevant content from knowledge base
            project_context: Project information

        Returns:
            Generated deliverable content
        """
        name = deliverable_spec.get("name", "")
        description = deliverable_spec.get("description", "")
        phase = deliverable_spec.get("phase", "")
        criteria = deliverable_spec.get("acceptance_criteria", [])
        template = deliverable_spec.get("template", "")

        # Format knowledge context
        kb_text = "\n\n---\n\n".join(knowledge_context[:5]) if knowledge_context else "No relevant documents available."

        # Format criteria
        criteria_text = "\n".join([
            f"- {c.get('description', c) if isinstance(c, dict) else c}"
            for c in criteria
        ]) if criteria else "No specific criteria provided."

        template_instruction = ""
        if template:
            template_instruction = f"\n**Template to Follow:**\n{template}\n"

        messages = [
            {
                "role": "system",
                "content": f"""You are an expert at creating project deliverables.

Generate high-quality, professional deliverable content that:
- Meets all acceptance criteria
- Follows best practices for {phase} phase deliverables
- Incorporates relevant project context
- Uses clear, professional language
- Includes appropriate structure and formatting

Use markdown formatting for structure (headers, lists, tables, etc.)."""
            },
            {
                "role": "user",
                "content": f"""Generate content for the following deliverable:

**Deliverable:** {name}
**Description:** {description}
**Phase:** {phase}
**Project:** {project_context.get('name', 'N/A')}

**Acceptance Criteria:**
{criteria_text}
{template_instruction}
**Relevant Project Knowledge:**
{kb_text}

Generate comprehensive deliverable content."""
            }
        ]

        try:
            content = await self.generate_completion(
                messages,
                max_tokens=3000  # Allow longer content generation
            )

            self.log_action("deliverable_generated", {
                "name": name,
                "phase": phase,
                "content_length": len(content)
            })

            return content

        except Exception as e:
            self.logger.error("deliverable_generation_failed", error=str(e))
            return f"# {name}\n\nError generating content: {str(e)}"

    async def suggest_improvements(
        self,
        deliverable_content: str,
        quality_assessment: Dict[str, Any]
    ) -> str:
        """
        Suggest specific improvements based on quality assessment.

        Args:
            deliverable_content: Current deliverable content
            quality_assessment: Previous quality assessment results

        Returns:
            Suggested improvements as formatted text
        """
        gaps = quality_assessment.get("gaps", [])
        recommendations = quality_assessment.get("recommendations", [])
        unmet_criteria = [
            c for c in quality_assessment.get("criteria_assessment", [])
            if not c.get("met", True)
        ]

        if not gaps and not unmet_criteria:
            return "No improvements needed. The deliverable meets all criteria."

        messages = [
            {
                "role": "system",
                "content": """You are a quality improvement consultant.

Provide specific, actionable improvements to enhance deliverable quality.
Focus on addressing gaps and unmet criteria with concrete suggestions."""
            },
            {
                "role": "user",
                "content": f"""Suggest improvements for this deliverable:

**Current Quality Score:** {quality_assessment.get('overall_score', 0)}/100

**Identified Gaps:**
{chr(10).join(f'- {gap}' for gap in gaps)}

**Unmet Criteria:**
{chr(10).join(f'- {c.get("criterion")}: {c.get("feedback")}' for c in unmet_criteria)}

**Recommendations:**
{chr(10).join(f'- {rec}' for rec in recommendations)}

**Current Content Preview:**
{deliverable_content[:1000]}

Provide specific, actionable improvements."""
            }
        ]

        try:
            improvements = await self.generate_completion(messages)
            return improvements
        except Exception as e:
            self.logger.error("improvement_suggestions_failed", error=str(e))
            return "Unable to generate improvement suggestions at this time."
