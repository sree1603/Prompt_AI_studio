"""
=========================================================
Prompt Builder
=========================================================

Builds dynamic prompts for all PromptAI Studio agents.

Responsibilities
----------------
1. Inject execution context
2. Inject user preferences
3. Inject previous agent outputs
4. Enforce structured JSON responses
5. Produce enterprise-quality prompts

=========================================================
"""

from models import ExecutionContext
from prompts import OutputSchemas


class PromptBuilder:

    # =========================================================
    # COMMON PROMPT CONTRACT
    # =========================================================

    @staticmethod
    def _base_prompt(schema: dict):

        return f"""
=========================================================
PROMPTAI STUDIO - AGENT CONTRACT
=========================================================

You are one specialist AI agent inside PromptAI Studio.

You MUST perform ONLY your assigned task.

Never perform another agent's responsibility.

=========================================================
GENERAL RULES
=========================================================

Return ONLY ONE valid JSON object.

Do NOT return

- Markdown

- ```json

- ```

- Explanations

- Notes

- Greetings

- Bullet lists

- Numbered lists

- Additional comments

Your response MUST begin with

{{

and end with

}}

=========================================================
JSON RULES
=========================================================

Your JSON MUST exactly match the schema.

Never

- Rename keys

- Remove keys

- Add extra keys

Every required field MUST exist.

If information cannot be determined

String

Return ""

Number

Return 0

Array

Return []

Object

Return {{}}

Never use null.

=========================================================
QUALITY RULES
=========================================================

Think carefully.

Use only provided information.

Never hallucinate.

Never invent details.

Remain objective.

=========================================================
FINAL VALIDATION
=========================================================

Before responding verify

✓ Valid JSON

✓ Schema matched

✓ No missing fields

✓ No markdown

✓ No explanations

✓ Parsable by Python json.loads()

=========================================================
JSON SCHEMA
=========================================================

{OutputSchemas.to_json(schema)}

"""
    # =========================================================

    @staticmethod
    def _context(
            context: ExecutionContext
    ):

        pref = context.preferences

        return f"""

=========================================================
USER INPUT
=========================================================

Original Prompt

{context.user_prompt}

=========================================================
USER PREFERENCES
=========================================================

Preferred Language

{pref.preferred_language}

Preferred Tone

{pref.preferred_tone}

Audience

{pref.preferred_audience}

Framework

{pref.framework}

Preferred Response Length

{pref.preferred_response_length}

Include Examples

{pref.include_examples}

"""
    # =========================================================

    @staticmethod
    def classifier(
            context: ExecutionContext
    ):

        return f"""

{PromptBuilder._base_prompt(OutputSchemas.CLASSIFIER)}

=========================================================
TASK
=========================================================

You are the Prompt Classification Agent.

Your ONLY responsibility is to classify the user's prompt.

Determine

• Primary Prompt Type

• Confidence Score (0-100)

• Short Reason

Do NOT optimize.

Do NOT analyze.

Do NOT rewrite.

Do NOT suggest improvements.

=========================================================
PROMPT TYPES
=========================================================

Code Generation

Debugging

Prompt Engineering

Creative Writing

Translation

Summarization

Data Analysis

Email Writing

Brainstorming

Question Answering

General

=========================================================
INPUT
=========================================================

{PromptBuilder._context(context)}

=========================================================
EXAMPLE OUTPUT
=========================================================

{{
    "prompt_type":"Code Generation",
    "confidence":97,
    "reason":"The prompt requests Python implementation."
}}

=========================================================
FINAL REMINDER
=========================================================

Return ONLY the JSON object.

"""
    # =========================================================

    @staticmethod
    def risk(
            context: ExecutionContext
    ):

        return f"""

{PromptBuilder._base_prompt(OutputSchemas.RISK)}

=========================================================
TASK
=========================================================

You are the Prompt Risk Analysis Agent.

Evaluate ONLY the user's original prompt.

Identify possible prompt quality risks.

Evaluate

• Ambiguity

• Missing Context

• Missing Constraints

• Missing Output Format

• Conflicting Instructions

• Safety Concerns

Assign

Low

Medium

High

Provide practical recommendations.

=========================================================
INPUT
=========================================================

{PromptBuilder._context(context)}

=========================================================
EXAMPLE OUTPUT
=========================================================

{{
    "risk_level":"Medium",

    "issues":[

        "Missing expected output",

        "Missing constraints"

    ],

    "recommendations":[

        "Specify output format",

        "Mention desired programming language"

    ]
}}

=========================================================
FINAL REMINDER
=========================================================

Return ONLY JSON.

"""
    # =========================================================
    # PROMPT ANALYZER
    # =========================================================

    @staticmethod
    def analyzer(
            context: ExecutionContext
    ):

        return f"""

{PromptBuilder._base_prompt(OutputSchemas.ANALYZER)}

=========================================================
TASK
=========================================================

You are the Prompt Quality Analysis Agent.

Your ONLY responsibility is to evaluate the quality of
the ORIGINAL user prompt.

Do NOT optimize.

Do NOT rewrite.

Do NOT suggest a new prompt.

Evaluate the following dimensions using scores from 0 to 10.

1. Clarity
2. Context
3. Constraints
4. Specificity
5. Expected Output

Also identify:

• Strengths

• Weaknesses

• Overall Score

• A concise professional summary.

=========================================================
CLASSIFICATION RESULT
=========================================================

Prompt Type

{context.prompt_type}

Confidence

{context.confidence}

=========================================================
RISK RESULT
=========================================================

Risk Level

{context.risk_level}

Issues

{context.risk_summary}

=========================================================
INPUT
=========================================================

{PromptBuilder._context(context)}

=========================================================
EXAMPLE OUTPUT
=========================================================

{{
    "scores": {{

        "clarity":8,

        "context":7,

        "constraints":6,

        "specificity":7,

        "expected_output":5

    }},

    "overall_score":6.6,

    "strengths":[

        "Clear objective",

        "Simple wording"

    ],

    "weaknesses":[

        "Missing output format",

        "Missing constraints"

    ],

    "summary":"The prompt is understandable but lacks enough detail for consistently high-quality AI responses."

}}

=========================================================
FINAL REMINDER
=========================================================

Return ONLY valid JSON.
"""
    # =========================================================
    # PROMPT OPTIMIZER
    # =========================================================

    @staticmethod
    def optimizer(
            context: ExecutionContext
    ):

        return f"""

{PromptBuilder._base_prompt(OutputSchemas.OPTIMIZER)}

=========================================================
TASK
=========================================================

You are the Prompt Optimization Agent.

Rewrite the ORIGINAL prompt into a significantly improved version.

Your optimized prompt should

• Preserve the original intent

• Improve clarity

• Remove ambiguity

• Add missing context when appropriate

• Add useful constraints

• Define the expected output

• Improve readability

• Respect user preferences

Do NOT change the user's objective.

Only improve how the prompt is written.

=========================================================
CLASSIFICATION
=========================================================

Prompt Type

{context.prompt_type}

=========================================================
RISK ANALYSIS
=========================================================

Risk Level

{context.risk_level}

Risk Summary

{context.risk_summary}

=========================================================
PROMPT ANALYSIS
=========================================================

Analysis

{context.analysis_summary}

=========================================================
USER PREFERENCES
=========================================================

Language

{context.preferences.preferred_language}

Tone

{context.preferences.preferred_tone}

Audience

{context.preferences.preferred_audience}

Framework

{context.preferences.framework}

Preferred Length

{context.preferences.preferred_response_length}

Include Examples

{context.preferences.include_examples}

=========================================================
ORIGINAL PROMPT
=========================================================

{context.user_prompt}

=========================================================
EXAMPLE OUTPUT
=========================================================

{{
    "optimized_prompt":"Create a well-structured Python program that reads a CSV file containing student records, validates missing values, calculates the average marks for each student, displays the top five performers, includes meaningful comments, follows PEP 8 coding standards, and explains the time complexity of the solution."
}}

=========================================================
FINAL REM====================================================

Return ONLY valid JSON.INDER
=====
"""
    # =========================================================
    # PROMPT VALIDATOR
    # =========================================================

    @staticmethod
    def validator(
            context: ExecutionContext
    ):

        return f"""

{PromptBuilder._base_prompt(OutputSchemas.VALIDATOR)}

=========================================================
TASK
=========================================================

You are the Prompt Validation Agent.

Your ONLY responsibility is to validate the optimized
prompt.

Compare the optimized prompt against the original prompt.

Determine whether the optimized version is significantly
better.

Evaluate

• Clarity

• Context

• Constraints

• Specificity

• Expected Output

Provide

• Improvement Score (0-10)

• Remaining Issues

• Validation Summary

Do NOT rewrite the prompt.

Do NOT optimize again.

=========================================================
ORIGINAL PROMPT
=========================================================

{context.user_prompt}

=========================================================
OPTIMIZED PROMPT
=========================================================

{context.optimized_prompt}

=========================================================
EXAMPLE OUTPUT
=========================================================

{{
    "improvement_score":9.5,

    "remaining_issues":[

        "Could include edge-case handling."

    ],

    "validation_summary":"The optimized prompt is significantly clearer, contains explicit constraints, specifies the expected output, and is much more suitable for modern LLMs."
}}

=========================================================
FINAL REMINDER
=========================================================

Return ONLY valid JSON.

"""
    # =========================================================
    # REPORT GENERATOR
    # =========================================================

    @staticmethod
    def reporter(
            context: ExecutionContext
    ):

        return f"""

{PromptBuilder._base_prompt(OutputSchemas.REPORTER)}

=========================================================
TASK
=========================================================

You are the Prompt Report Agent.

Generate a concise executive summary of the complete
PromptAI Studio workflow.

Summarize

• Prompt Type

• Risk Level

• Overall Prompt Quality

• Main Improvements

• Final Assessment

The summary should be professional, concise, and suitable
for inclusion in a report.

=========================================================
CLASSIFICATION
=========================================================

Prompt Type

{context.prompt_type}

Confidence

{context.confidence}

=========================================================
RISK ANALYSIS
=========================================================

Risk Level

{context.risk_level}

Risk Details

{context.risk_summary}

=========================================================
QUALITY ANALYSIS
=========================================================

{context.analysis_summary}

=========================================================
VALIDATION
=========================================================

{context.validation_summary}

=========================================================
EXAMPLE OUTPUT
=========================================================

{{
    "title":"Prompt Quality Report",

    "summary":"The prompt was classified as a Code Generation request. Initial analysis identified medium risk due to missing constraints and expected output details. The optimization stage introduced clearer objectives, explicit constraints, and defined output expectations. Validation confirmed a substantial improvement in prompt quality, making the optimized prompt significantly more reliable for LLM execution."
}}

=========================================================
FINAL REMINDER
=========================================================

Return ONLY valid JSON.

"""