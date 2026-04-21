import anthropic
from app.core.config import settings
from app.core.logging import logger

client = anthropic.Anthropic(api_key=settings.ANTHROPIC_API_KEY)


class AIService:
    @staticmethod
    def analyze_code(code: str, context: str = "") -> str:
        if not settings.ANTHROPIC_API_KEY:
            logger.warning("ANTHROPIC_API_KEY not set, returning mock response")
            return f"Analysis of code (length {len(code)} chars): No API key configured"

        try:
            response = client.messages.create(
                model="claude-sonnet-4-20250514",
                max_tokens=1024,
                messages=[
                    {
                        "role": "user",
                        "content": f"Analyze this code and provide feedback:\n\n{context}\n\n```{code}```"
                    }
                ]
            )
            return response.content[0].text
        except Exception as e:
            logger.error(f"AI analysis failed: {e}")
            return f"Analysis failed: {str(e)}"

    @staticmethod
    def review_architecture(schema: str, requirements: str) -> str:
        if not settings.ANTHROPIC_API_KEY:
            return "Architecture review: No API key configured"

        try:
            response = client.messages.create(
                model="claude-sonnet-4-20250514",
                max_tokens=1024,
                messages=[
                    {
                        "role": "user",
                        "content": f"Review this architecture schema and requirements:\n\nRequirements:\n{requirements}\n\nSchema:\n{schema}"
                    }
                ]
            )
            return response.content[0].text
        except Exception as e:
            logger.error(f"Architecture review failed: {e}")
            return f"Review failed: {str(e)}"

    @staticmethod
    def assess_scaling_needs(metrics: dict) -> str:
        if not settings.ANTHROPIC_API_KEY:
            return "Scaling assessment: No API key configured"

        try:
            response = client.messages.create(
                model="claude-sonnet-4-20250514",
                max_tokens=1024,
                messages=[
                    {
                        "role": "user",
                        "content": f"Analyze these metrics for scaling needs:\n\n{metrics}"
                    }
                ]
            )
            return response.content[0].text
        except Exception as e:
            logger.error(f"Scaling assessment failed: {e}")
            return f"Assessment failed: {str(e)}"


ai_service = AIService()