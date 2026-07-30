"""
========================================================

Prompt Execution Model

Stores one completed prompt optimization.

========================================================
"""

from dataclasses import dataclass

from dataclasses import asdict

from datetime import datetime


@dataclass
class PromptExecution:

    timestamp: str

    original_prompt: str

    prompt_type: str

    risk_level: str

    quality_score: float

    optimized_prompt: str

    validation_summary: str

    report_path: str = ""

    ##################################################

    @classmethod
    def create(cls,
               original_prompt,
               prompt_type,
               risk_level,
               quality_score,
               optimized_prompt,
               validation_summary):

        return cls(

            timestamp=datetime.now().strftime(
                "%d-%m-%Y %H:%M:%S"
            ),

            original_prompt=original_prompt,

            prompt_type=prompt_type,

            risk_level=risk_level,

            quality_score=quality_score,

            optimized_prompt=optimized_prompt,

            validation_summary=validation_summary

        )

    ##################################################

    def to_dict(self):

        return asdict(self)