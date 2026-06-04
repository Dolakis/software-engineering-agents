from abc import ABC, abstractmethod


class BaseBackend(ABC):
    """Abstract interface for LLM backends. Swap implementations without changing agent code."""

    @abstractmethod
    def complete(self, system_prompt: str, message: str) -> str:
        """Send a message to the model and return the response text."""
        pass
