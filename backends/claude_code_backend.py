import subprocess
from .base_backend import BaseBackend


class ClaudeCodeBackend(BaseBackend):
    """
    Calls the locally installed `claude` CLI in print mode.
    No API key needed — uses your existing Claude Code subscription.
    """

    def __init__(self, timeout: int = 180):
        self.timeout = timeout

    def complete(self, system_prompt: str, message: str) -> str:
        # Embed the system prompt in the message since the CLI has one context window
        full_prompt = f"<system>\n{system_prompt}\n</system>\n\n{message}"

        result = subprocess.run(
            ["claude", "-p", full_prompt],
            capture_output=True,
            text=True,
            timeout=self.timeout,
        )

        if result.returncode != 0:
            raise RuntimeError(
                f"Claude CLI exited with code {result.returncode}.\n"
                f"stderr: {result.stderr.strip()}"
            )

        return result.stdout.strip()
