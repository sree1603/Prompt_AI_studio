"""
=========================================================

Context Manager

Creates and manages one ExecutionContext
during a Crew execution.

=========================================================
"""

from models import ExecutionContext
from memory.manager import MemoryManager


class ContextManager:

    def __init__(self):

        self.memory = MemoryManager()

        self.context = None

    ######################################################

    def create_context(self, user_prompt: str):

        """
        Creates a fresh execution context.
        """

        preferences = self.memory.load()

        self.context = ExecutionContext(

            user_prompt=user_prompt,

            preferences=preferences

        )

        return self.context

    ######################################################

    def get_context(self):

        """
        Returns current execution context.
        """

        return self.context

    ######################################################


    def reset(self):

        self.context = None

    ######################################################

    def update(self, **kwargs):
        """
        Updates one or more fields in the execution context.

        Example:
            update(prompt_type="Code Generation")
            update(risk_level="Low", confidence=95)
        """

        if self.context is None:
            raise RuntimeError("Execution context has not been created.")

        for key, value in kwargs.items():

            if hasattr(self.context, key):

                setattr(
                    self.context,
                    key,
                    value
                )

            else:
                raise AttributeError(
                    f"ExecutionContext has no field '{key}'."
                )