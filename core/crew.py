"""
=========================================================
Crew Orchestrator

Coordinates the complete PromptAI Studio workflow.

Workflow

User Prompt
    ↓
Classifier
    ↓
Risk Analyzer
    ↓
Prompt Analyzer
    ↓
Prompt Optimizer
    ↓
Prompt Validator
    ↓
Report Generator

=========================================================
"""

import json

from crewai import Crew

from core.agents import AgentFactory
from core.tasks import TaskFactory

from context_engine.context_manager import ContextManager
from reports.history_manager import HistoryManager
from reports.report_generator import ReportGenerator

from models import ExecutionContext


class CrewOrchestrator:

    def __init__(
            self,
            context_manager: ContextManager,
            history_manager: HistoryManager
    ):

        self.context_manager = context_manager
        self.history_manager = history_manager

        self.agent_factory = AgentFactory()
        self.task_factory = TaskFactory()

        self.report_generator = ReportGenerator()

    # =====================================================
    # Execute One Crew Task
    # =====================================================

    def _execute(
            self,
            agent,
            task
    ):

        crew = Crew(

            agents=[agent],

            tasks=[task],

            verbose=True,

            cache = False

        )

        result = crew.kickoff()

        return str(result)
    # =====================================================
    # CLASSIFIER
    # =====================================================

    def _run_classifier(
            self,
            context: ExecutionContext
    ):

        agent = self.agent_factory.classifier()

        task = self.task_factory.classifier(
            agent,
            context
        )

        result = self._execute(
            agent,
            task
        )

        try:
            data = json.loads(result)

        except json.JSONDecodeError:

            raise RuntimeError(
                f"Invalid JSON returned:\n{result}"
            )

        self.context_manager.update(

            prompt_type=data["prompt_type"],

            confidence=data["confidence"]

        )

        return data
    # =====================================================
    # RISK
    # =====================================================

    def _run_risk(
            self,
            context: ExecutionContext
    ):

        agent = self.agent_factory.risk()

        task = self.task_factory.risk(
            agent,
            context
        )

        result = self._execute(
            agent,
            task
        )

        try:
            data = json.loads(result)

        except json.JSONDecodeError:

            raise RuntimeError(
                f"Invalid JSON returned:\n{result}"
            )

        self.context_manager.update(

            risk_level=data["risk_level"],

            risk_summary="\n".join(data["issues"])

        )

        return data
    # =====================================================
    # ANALYZER
    # =====================================================

    def _run_analyzer(
            self,
            context: ExecutionContext
    ):

        agent = self.agent_factory.analyzer()

        task = self.task_factory.analyzer(
            agent,
            context
        )

        result = self._execute(
            agent,
            task
        )

        try:
            data = json.loads(result)

        except json.JSONDecodeError:

            raise RuntimeError(
                f"Invalid JSON returned:\n{result}"
            )

        self.context_manager.update(

            analysis_summary=data["summary"]

        )

        return data
    # =====================================================
    # OPTIMIZER
    # =====================================================

    def _run_optimizer(
            self,
            context: ExecutionContext
    ):

        agent = self.agent_factory.optimizer()

        task = self.task_factory.optimizer(
            agent,
            context
        )

        result = self._execute(
            agent,
            task
        )

        try:
            data = json.loads(result)

        except json.JSONDecodeError:

            raise RuntimeError(
                f"Invalid JSON returned:\n{result}"
            )

        self.context_manager.update(

            optimized_prompt=data["optimized_prompt"]
        )

        return data


    # =====================================================
    # VALIDATOR
    # =====================================================

    def _run_validator(
            self,
            context: ExecutionContext
    ):

        agent = self.agent_factory.validator()

        task = self.task_factory.validator(
            agent,
            context
        )

        result = self._execute(
            agent,
            task
        )

        try:
            data = json.loads(result)

        except json.JSONDecodeError:

            raise RuntimeError(
                f"Invalid JSON returned:\n{result}"
            )

        self.context_manager.update(

            validation_summary=data["validation_summary"]

        )

        return data


    # =====================================================
    # REPORTER
    # =====================================================

    def _run_reporter(
            self,
            context: ExecutionContext
    ):

        agent = self.agent_factory.reporter()

        task = self.task_factory.reporter(
            agent,
            context
        )

        result = self._execute(
            agent,
            task
        )

        try:
            data = json.loads(result)

        except json.JSONDecodeError:

            raise RuntimeError(
                f"Invalid JSON returned:\n{result}"
            )

        return data
    # =====================================================
    # MAIN WORKFLOW
    # =====================================================

    def run(
            self,
            user_prompt: str
    ):

        # Create execution context

        context = self.context_manager.create_context(
            user_prompt
        )

        # ------------------------------
        # Classification
        # ------------------------------

        classifier = self._run_classifier(context)

        context = self.context_manager.context

        # ------------------------------
        # Risk Analysis
        # ------------------------------

        risk = self._run_risk(context)

        context = self.context_manager.context

        # ------------------------------
        # Prompt Analysis
        # ------------------------------

        analysis = self._run_analyzer(context)

        context = self.context_manager.context

        # ------------------------------
        # Optimization
        # ------------------------------

        optimizer = self._run_optimizer(context)

        context = self.context_manager.context

        # ------------------------------
        # Validation
        # ------------------------------

        validation = self._run_validator(context)

        context = self.context_manager.context

        # ------------------------------
        # Report
        # ------------------------------

        report = self._run_reporter(context)

        # ------------------------------
        # Save History
        # ------------------------------

        self.history_manager.save(context)

        # ------------------------------
        # Generate Final Report
        # ------------------------------

        final_report = self.report_generator.generate(
            context=context,
            report_json=report
        )

        return {

            "context": context,

            "classifier": classifier,

            "risk": risk,

            "analysis": analysis,

            "optimizer": optimizer,

            "validator": validation,

            "report": report,

            "final_report": final_report

        }