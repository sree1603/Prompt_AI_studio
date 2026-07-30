"""
========================================================

Execution Context

Contains all information needed
for one CrewAI execution.

========================================================
"""

from dataclasses import dataclass

from models.preferences import UserPreferences


@dataclass
class ExecutionContext:

    user_prompt: str

    preferences: UserPreferences

    prompt_type: str = ""

    confidence: float = 0

    risk_level: str = ""

    risk_summary: str = ""

    analysis_summary: str = ""

    optimized_prompt: str = ""

    validation_summary: str = ""