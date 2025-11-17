from typing import Dict, Any, List
from app.agents.base_agent import BaseAgent
from datetime import datetime


class NotificationAgent(BaseAgent):
    """
    Notification Agent that sends role-based alerts and warnings to users.
    Handles escalation and smart notification batching.
    """

    def __init__(self):
        super().__init__(name="Notification Agent")

    def build_system_prompt(self, context: Dict[str, Any]) -> str:
        """Build system prompt for notification generation."""
        return """You are a notification specialist for project management.

**Your Role:**
Generate clear, actionable notifications for project team members based on:
- User role and responsibilities
- Event urgency and impact
- Notification preferences
- Previous notification history

**Notification Types:**
1. **Critical**: Requires immediate action (project blockers, critical issues)
2. **Important**: Requires action within 24-48 hours (approaching deadlines, new assignments)
3. **Informational**: Keep users informed (status updates, completions)
4. **Reminder**: Gentle nudges (upcoming due dates, pending reviews)

**Guidelines:**
- Subject line: Clear, concise (max 60 chars)
- Body: Action-oriented, specific, includes context
- Call-to-action: One clear next step
- Tone: Professional but friendly
- Urgency: Appropriate to severity

**Output Format:**
```json
{
    "subject": "Clear subject line",
    "body": "Detailed message body",
    "priority": "critical|important|informational|reminder",
    "action_required": true/false,
    "action_url": "URL to relevant page",
    "action_text": "Button text",
    "metadata": {
        "category": "deliverable|raid|milestone|team",
        "entity_id": "UUID"
    }
}
```
"""

    async def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate notification content.

        Args:
            input_data: {
                "event_type": str,
                "event_data": dict,
                "recipient_role": str,
                "project_context": dict
            }

        Returns:
            {
                "notification": dict,
                "should_send": bool,
                "recommended_channels": list
            }
        """
        event_type = input_data.get("event_type", "")
        event_data = input_data.get("event_data", {})
        recipient_role = input_data.get("recipient_role", "team_member")
        project_context = input_data.get("project_context", {})

        messages = [
            {
                "role": "system",
                "content": self.build_system_prompt(project_context)
            },
            {
                "role": "user",
                "content": f"""Generate a notification for the following event:

**Event Type:** {event_type}
**Recipient Role:** {recipient_role}
**Project:** {project_context.get('name', 'N/A')}

**Event Details:**
{self._format_event_data(event_data)}

Generate an appropriate notification in JSON format."""
            }
        ]

        try:
            notification = await self.generate_structured_output(messages)

            # Determine channels based on priority
            channels = self._determine_channels(
                notification.get("priority", "informational")
            )

            self.log_action("notification_generated", {
                "event_type": event_type,
                "priority": notification.get("priority"),
                "channels": channels
            })

            return {
                "notification": notification,
                "should_send": True,
                "recommended_channels": channels
            }

        except Exception as e:
            self.logger.error("notification_generation_failed", error=str(e))
            return {
                "notification": None,
                "should_send": False,
                "recommended_channels": []
            }

    def _format_event_data(self, event_data: Dict[str, Any]) -> str:
        """Format event data for the prompt."""
        lines = []
        for key, value in event_data.items():
            lines.append(f"- {key}: {value}")
        return "\n".join(lines)

    def _determine_channels(self, priority: str) -> List[str]:
        """Determine notification channels based on priority."""
        channel_map = {
            "critical": ["email", "in_app", "teams"],
            "important": ["email", "in_app"],
            "informational": ["in_app"],
            "reminder": ["in_app", "email"]
        }
        return channel_map.get(priority, ["in_app"])

    async def batch_notifications(
        self,
        notifications: List[Dict[str, Any]],
        user_preferences: Dict[str, Any]
    ) -> List[Dict[str, Any]]:
        """
        Batch multiple notifications intelligently.

        Args:
            notifications: List of notification objects
            user_preferences: User's notification preferences

        Returns:
            List of batched notifications (may combine some)
        """
        if not user_preferences.get("batch_enabled", True):
            return notifications

        # Don't batch critical notifications
        critical = [n for n in notifications if n.get("priority") == "critical"]
        non_critical = [n for n in notifications if n.get("priority") != "critical"]

        if len(non_critical) <= 1:
            return notifications

        # Group by category
        by_category = {}
        for notif in non_critical:
            category = notif.get("metadata", {}).get("category", "general")
            if category not in by_category:
                by_category[category] = []
            by_category[category].append(notif)

        # Create digest notifications for categories with 3+ items
        batched = critical.copy()

        for category, notifs in by_category.items():
            if len(notifs) >= 3:
                digest = self._create_digest(category, notifs)
                batched.append(digest)
            else:
                batched.extend(notifs)

        return batched

    def _create_digest(
        self,
        category: str,
        notifications: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """Create a digest notification from multiple notifications."""
        count = len(notifications)
        items = [n.get("subject", "") for n in notifications[:5]]
        items_text = "\n".join(f"• {item}" for item in items)

        if count > 5:
            items_text += f"\n• ...and {count - 5} more"

        return {
            "subject": f"{count} {category} updates",
            "body": f"You have {count} new {category} updates:\n\n{items_text}",
            "priority": "informational",
            "action_required": False,
            "action_url": f"/projects/{category}",
            "action_text": "View All",
            "metadata": {
                "category": category,
                "is_digest": True,
                "item_count": count
            }
        }

    def should_escalate(
        self,
        notification: Dict[str, Any],
        response_time_hours: float,
        threshold_hours: float = 24.0
    ) -> bool:
        """
        Determine if a notification should be escalated.

        Args:
            notification: The notification object
            response_time_hours: Hours since notification sent
            threshold_hours: Escalation threshold

        Returns:
            True if should escalate
        """
        if notification.get("priority") == "critical":
            threshold_hours = 2.0  # Escalate critical after 2 hours
        elif notification.get("priority") == "important":
            threshold_hours = 12.0  # Escalate important after 12 hours

        return (
            notification.get("action_required", False)
            and response_time_hours >= threshold_hours
        )
