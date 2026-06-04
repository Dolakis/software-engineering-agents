from backends.base_backend import BaseBackend


class BaseAgent:
    """
    Base class for all agents.
    Each agent has a role (system prompt) and a backend (how it talks to Claude).
    Swap the backend without changing any agent code.
    """

    def __init__(self, backend: BaseBackend, system_prompt: str, name: str):
        self.backend = backend
        self.system_prompt = system_prompt
        self.name = name

    def run(self, message: str) -> str:
        print(f"  [{self.name}] thinking...")
        response = self.backend.complete(self.system_prompt, message)
        print(f"  [{self.name}] done.")
        return response
