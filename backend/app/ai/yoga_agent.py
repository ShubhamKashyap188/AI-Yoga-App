"""AI Yoga Agent using LangChain and OpenAI."""
import logging
from typing import Optional
from langchain.chat_models import ChatOpenAI
from langchain.prompts import ChatPromptTemplate
from langchain.schema import HumanMessage, SystemMessage
from app.config import settings
from app.ai.prompt_templates import get_yoga_system_prompt, get_yoga_chat_template

logger = logging.getLogger(__name__)


class YogaAIAgent:
    """AI agent for providing personalized yoga recommendations."""

    def __init__(self):
        """Initialize the Yoga AI Agent."""
        if not settings.OPENAI_API_KEY:
            raise ValueError("OPENAI_API_KEY not configured")

        self.llm = ChatOpenAI(
            model_name=settings.OPENAI_MODEL,
            temperature=0.7,
            api_key=settings.OPENAI_API_KEY,
        )
        self.system_prompt = get_yoga_system_prompt()

    async def chat(self, user_message: str, context: Optional[dict] = None) -> str:
        """
        Chat with the Yoga AI Agent.
        
        Args:
            user_message: User's question or request
            context: Optional context about the user (age, fitness_level, etc.)
            
        Returns:
            AI response
        """
        try:
            # Build context string if provided
            context_str = ""
            if context:
                context_str = self._build_context_string(context)

            # Create messages
            messages = [
                SystemMessage(content=self.system_prompt),
                HumanMessage(content=f"{context_str}\n\nUser Query: {user_message}"),
            ]

            # Get response from LLM
            response = await self.llm.apredict_messages(messages)
            return response.content

        except Exception as e:
            logger.error(f"Error in chat: {e}")
            raise

    async def generate_yoga_plan(
        self,
        age: int,
        fitness_goal: str,
        experience_level: str,
        injuries: list[str],
        duration_weeks: int = 4,
        sessions_per_week: int = 3,
    ) -> dict:
        """
        Generate a personalized yoga plan using AI.
        
        Args:
            age: User's age
            fitness_goal: fitness_goal (weight_loss, flexibility, strength, etc.)
            experience_level: beginner, intermediate, or advanced
            injuries: List of injuries or limitations
            duration_weeks: Duration of the plan in weeks
            sessions_per_week: Number of sessions per week
            
        Returns:
            Generated yoga plan dictionary
        """
        try:
            prompt = f"""
            Create a personalized {duration_weeks}-week yoga plan with {sessions_per_week} sessions per week for:
            
            Age: {age}
            Fitness Goal: {fitness_goal}
            Experience Level: {experience_level}
            Injuries/Limitations: {', '.join(injuries) if injuries else 'None'}
            
            Please provide:
            1. Weekly schedule with specific yoga poses
            2. Duration for each session
            3. Safety tips and modifications
            4. Expected results and progress timeline
            5. Recovery and rest days
            
            Format the response as a structured plan.
            """

            messages = [
                SystemMessage(content=self.system_prompt),
                HumanMessage(content=prompt),
            ]

            response = await self.llm.apredict_messages(messages)
            
            # Parse response into structured format
            return {
                "goal": fitness_goal,
                "experience_level": experience_level,
                "duration_weeks": duration_weeks,
                "sessions_per_week": sessions_per_week,
                "plan": response.content,
                "safety_tips": await self._extract_safety_tips(response.content),
                "modifications": await self._extract_modifications(response.content),
            }

        except Exception as e:
            logger.error(f"Error generating yoga plan: {e}")
            raise

    @staticmethod
    def _build_context_string(context: dict) -> str:
        """Build context string from user information."""
        parts = []
        if context.get("fitness_level"):
            parts.append(f"Fitness Level: {context['fitness_level']}")
        if context.get("fitness_goal"):
            parts.append(f"Fitness Goal: {context['fitness_goal']}")
        if context.get("age"):
            parts.append(f"Age: {context['age']}")
        if context.get("injuries"):
            parts.append(f"Injuries: {', '.join(context['injuries'])}")
        return "\n".join(parts)

    async def _extract_safety_tips(self, text: str) -> list[str]:
        """Extract safety tips from AI response."""
        try:
            prompt = f"""Extract only the safety tips from this text as a JSON list of strings:
            {text}"""
            messages = [HumanMessage(content=prompt)]
            response = await self.llm.apredict_messages(messages)
            
            # Simple parsing
            import json
            import re
            json_match = re.search(r'\[.*\]', response.content, re.DOTALL)
            if json_match:
                return json.loads(json_match.group())
            return []
        except:
            return []

    async def _extract_modifications(self, text: str) -> list[str]:
        """Extract modifications from AI response."""
        try:
            prompt = f"""Extract only the yoga pose modifications from this text as a JSON list of strings:
            {text}"""
            messages = [HumanMessage(content=prompt)]
            response = await self.llm.apredict_messages(messages)
            
            # Simple parsing
            import json
            import re
            json_match = re.search(r'\[.*\]', response.content, re.DOTALL)
            if json_match:
                return json.loads(json_match.group())
            return []
        except:
            return []
