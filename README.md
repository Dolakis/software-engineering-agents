# Software Engineering Agents

A multi-agent framework that runs a **Business Analyst → Developer → QA Engineer** pipeline using Claude as the AI backend.

Each agent is an independent Python class with a defined role. An orchestrator chains them together, passing output from one agent as input to the next.

## Architecture

```
Orchestrator
  ├── BAAgent      — converts requirements into user stories + acceptance criteria
  ├── DevAgent     — implements stories as production-ready code
  └── TesterAgent  — reviews code and writes tests
```

### Swappable backends

The agents don't know how they connect to Claude — that's the backend's job.

| Backend | When to use | API key needed? |
|---|---|---|
| `ClaudeCodeBackend` | Local development | No — uses your Claude Code subscription |
| `AnthropicApiBackend` | Production / CI | Yes — set `ANTHROPIC_API_KEY` |

## Project structure

```
software-engineering-agents/
├── agents/
│   ├── base_agent.py        ← shared agent loop
│   ├── ba_agent.py          ← Business Analyst
│   ├── dev_agent.py         ← Developer
│   └── tester_agent.py      ← QA Engineer
├── backends/
│   ├── base_backend.py      ← abstract interface
│   ├── claude_code_backend.py
│   └── anthropic_api_backend.py
├── orchestrator.py          ← chains the pipeline
├── examples/
│   └── expense_tracker_demo.py
└── requirements.txt
```

## Usage

### No API key (uses Claude Code CLI)

```bash
python examples/expense_tracker_demo.py
```

### With Anthropic API key

```bash
cp .env.example .env
# Add your key to .env
pip install anthropic python-dotenv
python examples/expense_tracker_demo.py --api
```

### Use agents individually

```python
from backends.claude_code_backend import ClaudeCodeBackend
from agents.ba_agent import BAAgent

backend = ClaudeCodeBackend()
ba = BAAgent(backend)

stories = ba.define_feature("Users should be able to reset their password via email")
print(stories)
```

### Run the full pipeline

```python
from backends.claude_code_backend import ClaudeCodeBackend
from orchestrator import SoftwareEngineeringOrchestrator

orchestrator = SoftwareEngineeringOrchestrator(ClaudeCodeBackend())
result = orchestrator.run_pipeline(
    requirement="Add two-factor authentication to the login flow",
    project_context="..."  # optional: contents of your project's CLAUDE.md
)
```

## Adding a new agent group

Create a new folder (e.g. `data-engineering-agents/`) with its own agents following the same pattern. All agent groups share the `backends/` package.
