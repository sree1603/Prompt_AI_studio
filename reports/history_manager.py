"""
=========================================================

History Manager

Stores PromptAI Studio execution history.

Each execution is stored as a JSON object inside

data/history.json

=========================================================
"""

import json
from pathlib import Path
from datetime import datetime
from config import HISTORY_FILE
from models import ExecutionContext


class HistoryManager:

    def __init__(self):

        self.history_file = Path(HISTORY_FILE)
        self.history_file.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        if not self.history_file.exists():

            with open(
                self.history_file,
                "w",
                encoding="utf-8"
            ) as f:

                json.dump([], f, indent=4)

    ###########################################################

    def load(self):

        with open(
            self.history_file,
            "r",
            encoding="utf-8"
        ) as f:

            return json.load(f)

    ###########################################################

    def save(
        self,
        context: ExecutionContext
    ):

        history = self.load()

        history.append(

            {

                "timestamp": datetime.now().strftime(
                    "%Y-%m-%d %H:%M:%S"
                ),

                "original_prompt": context.user_prompt,

                "optimized_prompt": context.optimized_prompt,

                "prompt_type": context.prompt_type,

                "confidence": context.confidence,

                "risk_level": context.risk_level,

                "risk_summary": context.risk_summary,

                "analysis_summary": context.analysis_summary,

                "validation_summary": context.validation_summary

            }

        )

        with open(
            self.history_file,
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                history,
                f,
                indent=4,
                ensure_ascii=False
            )

    ###########################################################

    def latest(
        self,
        count=10
    ):

        history = self.load()

        return list(reversed(history[-count:]))

    ###########################################################

    def clear(self):

        with open(
            self.history_file,
            "w",
            encoding="utf-8"
        ) as f:

            json.dump([], f, indent=4)