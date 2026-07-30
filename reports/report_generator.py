"""
=========================================================

Report Generator

Converts the final ExecutionContext into
a structured report.

No LLM calls are made here.

=========================================================
"""

from datetime import datetime

from models import ExecutionContext


class ReportGenerator:

    def __init__(self):
        pass

    ##########################################################

    def generate(
        self,
        context: ExecutionContext,
        report_json: dict
    ) -> dict:

        report = {

            "generated_at": datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            ),

            "original_prompt": context.user_prompt,

            "optimized_prompt": context.optimized_prompt,

            "classification": {

                "prompt_type": context.prompt_type,

                "confidence": context.confidence

            },

            "risk_analysis": {

                "risk_level": context.risk_level,

                "summary": context.risk_summary

            },

            "quality_analysis": {

                "summary": context.analysis_summary

            },

            "validation": {

                "summary": context.validation_summary

            },

            "executive_summary": {

                "title": report_json.get("title", ""),

                "summary": report_json.get("summary", "")

            }

        }

        return report