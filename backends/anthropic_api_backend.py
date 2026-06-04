import os
from .base_backend import BaseBackend


class AnthropicApiBackend(BaseBackend):
    """
    Calls the Anthropic API directly.
    Requires ANTHROPIC_API_KEY environment variable (or .env file).
    Install: pip install anthropic python-dotenv
    """

    def __init__(self, model: str = "claude-sonnet-4-6"):
        try:
            import anthropic
        except ImportError:
            raise ImportError("Run: pip install anthropic")

        from dotenv import load_dotenv
        load_dotenv()

        api_key = os.getenv("ANTHROPIC_API_KEY")
        if not api_key:
            raise ValueError(
                "ANTHROPIC_API_KEY not set. Add it to your .env file or environment."
            )

        self.client = anthropic.Anthropic(api_key=api_key)
        self.model = model

    def complete(self, system_prompt: str, message: str) -> str:
        response = self.client.messages.create(
            model=self.model,
            max_tokens=4096,
            system=system_prompt,
            messages=[{"role": "user", "content": message}],
        )
        return response.content[0].text
