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

- The orchestrator runs a linear workflow that passes an execution context through several specialized components.
- Components are organized as agents and tasks. The crew module builds and executes these pieces using the `crewai` helper.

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