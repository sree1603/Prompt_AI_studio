"""
=============================================================
Task Factory

Creates all CrewAI tasks.

Responsibilities
----------------
- Generate task descriptions using PromptBuilder
- Assign tasks to the correct agent
- Define expected outputs

Author:
PromptAI Studio
=============================================================
"""

from crewai import Task

from context_engine.prompt_builder import PromptBuilder


class TaskFactory:

    # =====================================================
    # Prompt Type Detection
    # =====================================================

    @staticmethod
    def classifier(agent, context):

        return Task(

            description=PromptBuilder.classifier(context),

            expected_output="""
Prompt Type:
Confidence:
Reason:
""",

            agent=agent

        )

    # =====================================================
    # Risk Analysis
    # =====================================================

    @staticmethod
    def risk(agent, context):

        return Task(

            description=PromptBuilder.risk(context),

            expected_output="""
Risk Level

Detected Issues

Recommendations
""",

            agent=agent

        )

    # =====================================================
    # Prompt Quality Analysis
    # =====================================================

    @staticmethod
    def analyzer(agent, context):

        return Task(

            description=PromptBuilder.analyzer(context),

            expected_output="""
Evaluation Scores

Clarity

Context

Constraints

Specificity

Expected Output

Strengths

Weaknesses

Overall Score
""",

            agent=agent

        )

    # =====================================================
    # Prompt Optimization
    # =====================================================

    @staticmethod
    def optimizer(agent, context):

        return Task(

            description=PromptBuilder.optimizer(context),

            expected_output="""
Return ONLY the optimized prompt.
""",

            agent=agent,



        )

    # =====================================================
    # Prompt Validation
    # =====================================================

    @staticmethod
    def validator(agent, context):

        return Task(

            description=PromptBuilder.validator(context),

            expected_output="""
Improvement Score

Remaining Weaknesses

Validation Summary
""",

            agent=agent,



        )

    # =====================================================
    # Report Generation
    # =====================================================

    @staticmethod
    def reporter(agent, context):

        return Task(

            description=PromptBuilder.reporter(context),

            expected_output="""
Professional Prompt Quality Report
""",

            agent=agent,



        )