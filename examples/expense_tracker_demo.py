"""
Demo: run the BA → Dev → Tester pipeline for the expense tracker project.

Usage (no API key needed):
    python examples/expense_tracker_demo.py

Usage (with Anthropic API key):
    python examples/expense_tracker_demo.py --api
"""

import sys
import os
import argparse

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from orchestrator import SoftwareEngineeringOrchestrator
from backends.claude_code_backend import ClaudeCodeBackend
from backends.anthropic_api_backend import AnthropicApiBackend

REQUIREMENT = (
    "An employee should be able to submit an expense report for manager approval. "
    "The report contains one or more expense line items, each with an amount, "
    "currency, category, and receipt. Once submitted, the report cannot be edited."
)

EXPENSE_TRACKER_CLAUDE_MD = r"C:\Users\Stipe\Projects\expense-tracker\CLAUDE.md"


def load_context() -> str:
    if os.path.exists(EXPENSE_TRACKER_CLAUDE_MD):
        with open(EXPENSE_TRACKER_CLAUDE_MD, "r", encoding="utf-8") as f:
            return f.read()
    return ""


def save_outputs(result: dict) -> None:
    output_dir = os.path.join(os.path.dirname(__file__), "output")
    os.makedirs(output_dir, exist_ok=True)

    files = {
        "stories.md": result["stories"],
        "implementation.md": result["implementation"],
        "review.md": result["review"],
    }

    for filename, content in files.items():
        path = os.path.join(output_dir, filename)
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"  Saved: {path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--api",
        action="store_true",
        help="Use Anthropic API backend instead of Claude Code CLI",
    )
    args = parser.parse_args()

    backend = AnthropicApiBackend() if args.api else ClaudeCodeBackend()
    backend_name = "Anthropic API" if args.api else "Claude Code CLI"
    print(f"\nBackend: {backend_name}")

    orchestrator = SoftwareEngineeringOrchestrator(backend)
    result = orchestrator.run_pipeline(
        requirement=REQUIREMENT,
        project_context=load_context(),
    )

    print("Saving outputs...")
    save_outputs(result)
