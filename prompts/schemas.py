"""
=========================================================
schemas.py

JSON Schemas used by PromptAI Studio.

Every CrewAI agent must return ONLY a JSON object
matching its schema.

These schemas are embedded inside the system prompts
by PromptBuilder and also document the expected output.

=========================================================
"""

import json


class OutputSchemas:

    # =====================================================
    # Prompt Classification
    # =====================================================

    CLASSIFIER = {
        "type": "object",
        "properties": {
            "prompt_type": {
                "type": "string"
            },
            "confidence": {
                "type": "number"
            },
            "reason": {
                "type": "string"
            }
        },
        "required": [
            "prompt_type",
            "confidence",
            "reason"
        ]
    }

    # =====================================================
    # Risk Analysis
    # =====================================================

    RISK = {
        "type": "object",
        "properties": {

            "risk_level": {
                "type": "string"
            },

            "issues": {
                "type": "array",
                "items": {
                    "type": "string"
                }
            },

            "recommendations": {
                "type": "array",
                "items": {
                    "type": "string"
                }
            }

        },
        "required": [
            "risk_level",
            "issues",
            "recommendations"
        ]
    }

    # =====================================================
    # Prompt Analysis
    # =====================================================

    ANALYZER = {

        "type": "object",

        "properties": {

            "scores": {

                "type": "object",

                "properties": {

                    "clarity": {"type": "number"},

                    "context": {"type": "number"},

                    "constraints": {"type": "number"},

                    "specificity": {"type": "number"},

                    "expected_output": {"type": "number"}

                }

            },

            "overall_score": {

                "type": "number"

            },

            "strengths": {

                "type": "array",

                "items": {

                    "type": "string"

                }

            },

            "weaknesses": {

                "type": "array",

                "items": {

                    "type": "string"

                }

            },

            "summary": {

                "type": "string"

            }

        },

        "required": [

            "scores",

            "overall_score",

            "strengths",

            "weaknesses",

            "summary"

        ]

    }

    # =====================================================
    # Optimizer
    # =====================================================

    OPTIMIZER = {

        "type": "object",

        "properties": {

            "optimized_prompt": {

                "type": "string"

            }

        },

        "required": [

            "optimized_prompt"

        ]

    }

    # =====================================================
    # Validator
    # =====================================================

    VALIDATOR = {

        "type": "object",

        "properties": {

            "improvement_score": {

                "type": "number"

            },

            "remaining_issues": {

                "type": "array",

                "items": {

                    "type": "string"

                }

            },

            "validation_summary": {

                "type": "string"

            }

        },

        "required": [

            "improvement_score",

            "remaining_issues",

            "validation_summary"

        ]

    }

    # =====================================================
    # Report Generator
    # =====================================================

    REPORTER = {

        "type": "object",

        "properties": {

            "title": {

                "type": "string"

            },

            "summary": {

                "type": "string"

            }

        },

        "required": [

            "title",

            "summary"

        ]

    }

    # =====================================================
    # Utility
    # =====================================================

    @staticmethod
    def to_json(schema: dict) -> str:
        """
        Pretty-print a schema for embedding in prompts.
        """
        return json.dumps(schema, indent=4)