from abc import ABC, abstractmethod
from typing import Optional, Dict, Any, List
from openai import AsyncOpenAI
from app.core.config import settings
import structlog

logger = structlog.get_logger()


class BaseAgent(ABC):
    """
    Base class for all AI agents in the platform.
    Provides common functionality for interacting with LLMs.
    """

    def __init__(self, name: str, model: Optional[str] = None):
        self.name = name
        self.model = model or settings.OPENAI_MODEL
        self.client = AsyncOpenAI(api_key=settings.OPENAI_API_KEY)
        self.logger = logger.bind(agent=name)

    async def generate_completion(
        self,
        messages: List[Dict[str, str]],
        temperature: Optional[float] = None,
        max_tokens: Optional[int] = None,
    ) -> str:
        """
        Generate a completion from the LLM.

        Args:
            messages: List of message dictionaries with 'role' and 'content'
            temperature: Sampling temperature (0-2)
            max_tokens: Maximum tokens to generate

        Returns:
            The generated text response
        """
        try:
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=temperature or settings.OPENAI_TEMPERATURE,
                max_tokens=max_tokens or settings.OPENAI_MAX_TOKENS,
            )

            content = response.choices[0].message.content
            self.logger.info(
                "completion_generated",
                model=self.model,
                tokens=response.usage.total_tokens
            )
            return content

        except Exception as e:
            self.logger.error("completion_failed", error=str(e))
            raise

    async def generate_structured_output(
        self,
        messages: List[Dict[str, str]],
        response_format: Dict[str, Any],
        temperature: Optional[float] = None,
    ) -> Dict[str, Any]:
        """
        Generate structured output (JSON) from the LLM.

        Args:
            messages: List of message dictionaries
            response_format: Expected response format/schema
            temperature: Sampling temperature

        Returns:
            Parsed JSON response
        """
        try:
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=temperature or settings.OPENAI_TEMPERATURE,
                response_format={"type": "json_object"},
            )

            import json
            content = json.loads(response.choices[0].message.content)
            self.logger.info("structured_output_generated", model=self.model)
            return content

        except Exception as e:
            self.logger.error("structured_output_failed", error=str(e))
            raise

    def build_system_prompt(self, context: Dict[str, Any]) -> str:
        """
        Build the system prompt for this agent.
        Should be overridden by subclasses.

        Args:
            context: Contextual information for the prompt

        Returns:
            System prompt string
        """
        return f"You are {self.name}, an AI assistant."

    @abstractmethod
    async def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Main processing method for the agent.
        Must be implemented by subclasses.

        Args:
            input_data: Input data for the agent to process

        Returns:
            Processing results
        """
        pass

    def log_action(self, action: str, details: Dict[str, Any]):
        """Log an agent action."""
        self.logger.info(
            "agent_action",
            action=action,
            details=details
        )
