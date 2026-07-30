"""
====================================================

Agent Factory

Creates all CrewAI agents.

Agents contain ONLY

- Role
- Goal
- Backstory

No large prompts.

====================================================
"""

from crewai import Agent
from fsspec import caching

from llm import llm


class AgentFactory:

    @staticmethod
    def classifier():

        return Agent(

            role="Prompt Classification Specialist",

            goal="Identify the category of a user's prompt accurately.",

            backstory=(
                "You specialize in understanding user intent and "
                "classifying prompts into predefined categories."
            ),

            verbose=True,

            llm=llm,
            cache=False

        )

    #########################################################

    @staticmethod
    def risk():

        return Agent(

            role="Prompt Risk Analyzer",

            goal="Identify weaknesses and risks in prompts.",

            backstory=(
                "You evaluate prompts for ambiguity, missing context, "
                "insufficient constraints, safety concerns, and clarity."
            ),

            verbose=True,

            llm=llm,
            cache= False

        )

    #########################################################

    @staticmethod
    def analyzer():

        return Agent(

            role="Prompt Quality Analyst",

            goal="Evaluate prompt quality using structured metrics.",

            backstory=(
                "You assess prompts using prompt engineering principles "
                "such as clarity, context, constraints, and specificity."
            ),

            verbose=True,

            llm=llm,
            cache=False

        )

    #########################################################

    @staticmethod
    def optimizer():

        return Agent(

            role="Senior Prompt Engineer",

            goal="Rewrite prompts into production-ready prompts.",

            backstory=(
                "You are an experienced Prompt Engineer capable of "
                "transforming weak prompts into high-quality prompts."
            ),

            verbose=True,

            llm=llm,
            cache=False

        )

    #########################################################

    @staticmethod
    def validator():

        return Agent(

            role="Prompt Validation Expert",

            goal="Compare prompts and evaluate improvements.",

            backstory=(
                "You verify whether prompt optimization has improved "
                "quality while preserving the user's intent."
            ),

            verbose=True,

            llm=llm,
            cache=False

        )

    #########################################################

    @staticmethod
    def reporter():

        return Agent(

            role="Prompt Report Generator",

            goal="Generate professional prompt quality reports.",

            backstory=(
                "You produce structured reports summarizing analysis, "
                "optimization, risks, and validation."
            ),

            verbose=True,

            llm=llm,
            cache=False

        )