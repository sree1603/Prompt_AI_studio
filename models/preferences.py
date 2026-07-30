"""
========================================================

User Preference Model

Represents user configurable settings.

========================================================
"""

from dataclasses import dataclass, asdict


@dataclass
class UserPreferences:

    preferred_language: str = "Python"

    preferred_tone: str = "Professional"

    preferred_output: str = "Markdown"

    preferred_audience: str = "Developers"

    preferred_response_length: str = "Medium"

    detail_level: str = "Detailed"

    framework: str = "None"

    coding_style: str = "PEP8"

    include_examples: bool = True

    ##################################################

    def to_dict(self):

        return asdict(self)