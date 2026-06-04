from agents.ba_agent import BAAgent
from agents.dev_agent import DevAgent
from agents.tester_agent import TesterAgent
from backends.base_backend import BaseBackend


class SoftwareEngineeringOrchestrator:
    """
    Chains the BA → Developer → QA pipeline.

    Each agent is independent — the orchestrator passes output from one
    as input to the next. Swap any agent or backend without changing this class.
    """

    def __init__(self, backend: BaseBackend):
        self.ba = BAAgent(backend)
        self.dev = DevAgent(backend)
        self.tester = TesterAgent(backend)

    def run_pipeline(self, requirement: str, project_context: str = "") -> dict:
        print("\n" + "=" * 60)
        print("  SOFTWARE ENGINEERING AGENT PIPELINE")
        print("=" * 60)

        print("\n[1/3] Business Analyst — defining stories...")
        stories = self.ba.define_feature(requirement)

        print("\n[2/3] Developer — implementing...")
        code = self.dev.implement(stories, project_context)

        print("\n[3/3] QA Engineer — reviewing & writing tests...")
        review = self.tester.review_and_test(code, stories)

        print("\n" + "=" * 60)
        print("  PIPELINE COMPLETE")
        print("=" * 60 + "\n")

        return {
            "requirement": requirement,
            "stories": stories,
            "implementation": code,
            "review": review,
        }
