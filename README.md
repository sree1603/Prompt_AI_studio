# PromptAI Studio

PromptAI Studio is a small framework for analyzing and optimizing user prompts for large language models. It implements a full prompt workflow: classification, risk analysis, prompt analysis, optimization, validation, and reporting.

## Key Features

- Prompt classification (determine prompt type & confidence)
- Risk analysis (identify potential safety/privacy issues)
- Prompt analysis & optimization (suggest improvements)
- Validation (check output quality and constraints)
- History and report generation
- Modular agent + task factories so components are replaceable

## Architecture Overview

PromptAI Studio uses a pipeline architecture where a central orchestrator (CrewOrchestrator) builds an ExecutionContext and passes it through a sequence of specialized components. The system is intentionally modular so LLM providers, task implementations, and reporting strategies can be swapped without changing the high-level workflow.

High-level flow (logical):

User Prompt → Context Manager → Classifier → Risk Analyzer → Prompt Analyzer → Optimizer → Validator → Reporter → History Manager / Report Generator

Key concepts:

- ExecutionContext: a single data object that carries the original prompt, intermediate summaries, risk findings, the optimized prompt, validation results, and metadata.
- Agents and Tasks: Agents encapsulate the LLM or agent implementation; Tasks describe the work to perform and the expected JSON structure. Factories create agents/tasks so implementations are pluggable.
- Crew AI (crewai): a lightweight runtime used to run one or more agents with their tasks. Crew handles execution, logging, and optional caching so orchestrator code remains simple.

Crew AI — highlighted

- Purpose: decouple "what to do" (Task) from "who does it" (Agent) and provide a small, consistent runtime for executing agent tasks.
- Main features: serial or parallel execution modes, verbose logging, optional caching, and standardized JSON outputs from agents.
- How core/crew.py uses it: CrewOrchestrator._execute constructs a Crew with a single agent and a single task and calls kickoff(); the returned result is parsed and applied to the ExecutionContext.
- Benefits: easier testing, ability to hot-swap LLM providers or agent strategies, and consistent error handling across pipeline steps.

Example (simplified) code flow in orchestrator:

1. context = context_manager.create_context(user_prompt)
2. agent = agent_factory.classifier(); task = task_factory.classifier(agent, context)
3. result = Crew(agents=[agent], tasks=[task], verbose=True, cache=False).kickoff()
4. parse JSON result and update context
5. repeat steps 2–4 for risk, analyzer, optimizer, validator, reporter
6. history_manager.save(context); final_report = report_generator.generate(context, report_json)

Operational notes:

- Each agent is expected to return JSON that the orchestrator parses; malformed JSON raises a RuntimeError to avoid silent failures.
- ContextManager centralizes the state and provides helper methods to update prompt_type, risk_level, summaries, and the optimized prompt.
- To support another LLM or execution strategy, implement a new Agent and register it in AgentFactory; no changes required in CrewOrchestrator itself.


## Repository Structure

- `app.py` - CLI / entrypoint for simple runs
- `config.py` - Configuration and constants
- `llm.py` - LLM integration wrappers
- `core/` - Core workflow implementation
  - `crew.py` - CrewOrchestrator: runs the full prompt workflow
  - `agents.py` - Factory for creating specialized agents
  - `tasks.py` - Factory for creating tasks to run with agents
- `context_engine/` - Context management & prompt builders
- `models/` - Data models (ExecutionContext, preferences, etc.)
- `memory/` - Local memory manager
- `prompts/` - Prompt schemas and templates
- `reports/` - History manager and report generator
- `ui/` - Minimal UI panels used by local tooling
- `data/` - Example data (history, user preferences)

## Quickstart (Run locally)

Prerequisites:
- Python 3.10+ recommended
- Git

Steps:

1. Clone the repo (or use the provided repo):
   git clone https://github.com/LeelaParvathiBanda/promptai-studio.git

2. Create and activate a virtual environment:
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1    # PowerShell
   .\.venv\Scripts\activate.bat    # cmd.exe

3. Install dependencies:
   pip install -r requirements.txt

4. Run the app (example):
   python app.py

Note: Some components require API keys or LLM credentials; configure those in environment variables or `config.py` as appropriate.

## Configuration

- `config.py` contains key configuration values. For secrets or API keys, prefer environment variables (e.g., `OPENAI_API_KEY`, `AZURE_API_KEY`).

## Development

- Branching: Create feature branches `feature/<name>` or `bugfix/<name>`.
- Commit messages: Use clear, concise messages. Push branches to remote and open PRs for review.
- Tests: Add tests under `tests/` (not present yet). Use pytest when adding test coverage.

## How components work (brief)

- CrewOrchestrator (core/crew.py)
  - Builds an ExecutionContext from user input
  - Runs classifier, risk analyzer, analyzer, optimizer, validator, reporter
  - Saves history and generates a final report

- Agent & Task Factories
  - Factories decouple implementation of agents and tasks so different LLMs or strategies can be plugged in easily.

## Adding collaborators

1. On GitHub go to: `Settings` → `Collaborators and teams` → `Add people`
2. Enter GitHub username and grant role (Read / Write / Admin)

## Contributing

- Fork the repo or ask to be added as a collaborator.
- Open issues for bugs or feature requests.
- Send pull requests from feature branches; include tests where possible.

## License

This project does not include a license file in the repository by default. To make it open source, add a LICENSE (for example, MIT) at the repository root.

## Contact

Owner: LeelaParvathiBanda (GitHub)

---

If you want, I can expand any section (installation, architecture diagrams, example prompts, or CI config).