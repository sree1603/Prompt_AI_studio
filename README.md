# PromptAI Studio

PromptAI Studio is a project I built to explore how multiple AI agents can work together to improve the quality of prompts given to Large Language Models (LLMs).

Instead of directly sending a user prompt to an LLM, the application takes it through a series of steps. It first understands the type of prompt, checks for possible risks, analyzes how clearly the prompt is written, and then generates an improved version. The optimized prompt is also validated before the final results are presented.

The project uses **CrewAI** to manage the different agents and **Streamlit** for the user interface.

## What does it do?

A user can enter a prompt and run it through the analysis workflow. Each stage handles a specific part of the process.

- **Prompt Classification:** Identifies the type of prompt and its category.
- **Risk Analysis:** Checks the prompt for potential safety and privacy concerns.
- **Prompt Analysis:** Examines the prompt to identify unclear instructions, missing context, and areas that could be improved.
- **Prompt Optimization:** Generates an improved version of the original prompt.
- **Validation:** Checks the optimized prompt against the expected requirements.
- **History and Reports:** Keeps track of previous analyses and presents the results in a structured format.

## Live Demo

[Try PromptAI Studio](https://multiagent-prompt-optimiser.streamlit.app/)

## How it works

The application follows a sequential multi-agent workflow. Each agent handles one task, and the output from one stage is made available to the next stage.

The overall workflow looks like this:

```text
          User Input
              |
              v
       Context Manager
              |
              v
      Prompt Classifier
              |
              v
        Risk Analyzer
              |
              v
       Prompt Analyzer
              |
              v
          Optimizer
              |
              v
          Validator
              |
              v
           Reporter
              |
              v
       Final Results
              |
              v
       History Manager
```

A central `CrewOrchestrator` manages this process. It creates an execution context for each prompt and coordinates the agents and their corresponding tasks.

The execution context stores the original prompt along with the information collected at each stage. This allows the different agents to work with the same prompt data without having to manage the entire workflow independently.

CrewAI is used to execute the agents and their tasks, while separate factories handle their creation. This keeps the individual workflow components organized and makes it easier to modify them independently.

## Evaluation Results

I tested the optimizer on 20 short prompts. A separate LLM scored each prompt from 0 to 10, before and after optimization.

| Criterion | Before | After |
|---|---|---|
| Clarity | 2.50 | 9.45 |
| Context | 0.90 | 8.00 |
| Constraints | 0.45 | 9.30 |
| Output format | 0.45 | 9.05 |
| Consistency | 10.00 | 8.65 |
| Safety | 10.00 | 10.00 |
| **Average** | **4.05** | **9.07** |

The average score improved on 19 of 20 prompts.

**Limitations:** These are LLM-judged scores of prompt quality, not of the answers the prompts produce. The run had the ReAct framework preference enabled, which added ReAct to some tasks that didn't need it. The test set had no risky prompts, so the safety score is not informative.

See [`evaluate.py`](evaluate.py), [`test_prompts.csv`](test_prompts.csv) and [`eval_results.csv`](eval_results.csv).

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| CrewAI | Multi-agent orchestration |
| Streamlit | User interface |
| Google Generative AI | LLM integration |
| Groq | LLM integration |
| LiteLLM | LLM provider integration |
| Pandas | Data handling |
| Python-dotenv | Environment configuration |

## Project Structure

```text
Prompt_AI_studio/
│
├── app.py
├── config.py
├── llm.py
├── requirements.txt
├── pyproject.toml
│
├── core/
│   ├── crew.py
│   ├── agents.py
│   └── tasks.py
│
├── context_engine/
│   ├── context_manager.py
│   └── ...
│
├── models/
├── memory/
├── prompts/
├── reports/
├── ui/
└── data/
```

A brief look at the important files:

- `app.py` – Main Streamlit application and entry point.
- `config.py` – Stores application configuration and settings.
- `llm.py` – Handles LLM-related integrations.
- `core/crew.py` – Coordinates the multi-agent workflow.
- `core/agents.py` – Contains the agent creation logic.
- `core/tasks.py` – Defines the tasks assigned to the agents.
- `context_engine/` – Manages prompt context and the information passed between workflow stages.
- `models/` – Contains the data models used by the application.
- `prompts/` – Stores the prompt templates and instructions used by the agents.
- `reports/` – Handles analysis history and report generation.
- `ui/` – Contains the Streamlit interface components.
- `memory/` – Handles local memory-related functionality.
- `data/` – Stores application data and preferences.

## Running the Project Locally

### Prerequisites

- Python 3.10 or later
- Git
- API credentials for the configured LLM provider

### 1. Clone the repository

```bash
git clone https://github.com/sree1603/Prompt_AI_studio.git
cd Prompt_AI_studio
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

**Linux / macOS:**
```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API credentials

Configure the API credentials required by your selected LLM provider. Keep API keys in environment variables or a local `.env` file rather than committing them to GitHub.

### 5. Start the application

```bash
streamlit run app.py
```

Streamlit will provide a local URL where you can access the application in your browser.

## What I Learned

Working on this project gave me practical experience with:

- Designing a multi-agent workflow using CrewAI.
- Breaking a larger AI task into smaller, specialized tasks.
- Creating agents and defining the tasks they are responsible for.
- Managing shared context and passing intermediate results between agents.
- Integrating LLM providers into a Python application.
- Handling structured outputs from LLM-based tasks.
- Building an interactive interface using Streamlit.

## Future Improvements

Some areas I would like to explore further include improving the validation process, supporting additional LLM providers, and making the workflow more flexible for different types of prompts.

## Repository

**GitHub:** https://github.com/sree1603/Prompt_AI_studio
