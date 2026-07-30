from pathlib import Path

# ==========================================================
# APPLICATION
# ==========================================================

APP_NAME = "PromptAI Studio"
APP_VERSION = "1.0.0"

# ==========================================================
# PROJECT PATHS
# ==========================================================

from pathlib import Path

BASE_DIR = Path(__file__).parent

DATA_DIR = BASE_DIR / "data"

REPORT_DIR = BASE_DIR / "reports" / "exports"

ASSET_DIR = BASE_DIR / "assets"

MEMORY_FILE = DATA_DIR / "user_preferences.json"

HISTORY_FILE = DATA_DIR / "history.json"
# ==========================================================
# LLM SETTINGS
# ==========================================================

MODEL = "groq/llama-3.3-70b-versatile"

TEMPERATURE = 0.2

MAX_TOKENS = 4096

# ==========================================================
# REPORT SETTINGS
# ==========================================================

REPORT_FORMATS = [
    "Markdown",
    "Text"
]

# ==========================================================
# PROMPT CATEGORIES
# ==========================================================

PROMPT_TYPES = [

    "Code Generation",

    "Debugging",

    "Testing",

    "Automation",

    "SQL",

    "Documentation",

    "Email",

    "Resume",

    "Research",

    "Translation",

    "Summarization",

    "Blog",

    "General"
]

# ==========================================================
# RISK LEVELS
# ==========================================================

RISK_LEVELS = [

    "Low",

    "Medium",

    "High"
]

# ==========================================================
# DEFAULT MEMORY
# ==========================================================

DEFAULT_MEMORY = {

    "preferred_language": "Python",

    "preferred_tone": "Professional",

    "preferred_output": "Markdown",

    "preferred_audience": "Developers",

    "preferred_response_length": "Medium",

    "detail_level": "Detailed",

    "framework": "None",

    "coding_style": "PEP8",

    "include_examples": True
}