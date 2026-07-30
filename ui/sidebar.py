"""
=========================================================

Sidebar

Handles user preferences and memory settings.

=========================================================
"""

import streamlit as st

from memory.manager import MemoryManager
from reports.history_manager import HistoryManager
from models import UserPreferences


memory = MemoryManager()
history = HistoryManager()


LANGUAGE_OPTIONS = [
    "English",
    "Python",
    "Java",
    "C++",
    "JavaScript",
    "SQL"
]

TONE_OPTIONS = [
    "Professional",
    "Friendly",
    "Academic",
    "Technical",
    "Creative"
]

AUDIENCE_OPTIONS = [
    "General",
    "Beginner",
    "Student",
    "Developer",
    "Researcher",
    "Business"
]

FRAMEWORK_OPTIONS = [
    "None",
    "Chain of Thought",
    "ReAct",
    "Few Shot",
    "Zero Shot"
]

LENGTH_OPTIONS = [
    "Short",
    "Medium",
    "Long"
]


def get_index(options, value):
    """
    Safely return the index of a saved preference.
    Falls back to the first option if the value is invalid.
    """
    return options.index(value) if value in options else 0


def render_sidebar():

    st.sidebar.title("⚙️ Preferences")

    # ----------------------------------------------------
    # Load Saved Preferences
    # ----------------------------------------------------

    prefs = memory.load()

    # ----------------------------------------------------
    # Language
    # ----------------------------------------------------

    language = st.sidebar.selectbox(
        "Preferred Language",
        LANGUAGE_OPTIONS,
        index=get_index(
            LANGUAGE_OPTIONS,
            prefs.preferred_language
        )
    )

    # ----------------------------------------------------
    # Tone
    # ----------------------------------------------------

    tone = st.sidebar.selectbox(
        "Preferred Tone",
        TONE_OPTIONS,
        index=get_index(
            TONE_OPTIONS,
            prefs.preferred_tone
        )
    )

    # ----------------------------------------------------
    # Audience
    # ----------------------------------------------------

    audience = st.sidebar.selectbox(
        "Target Audience",
        AUDIENCE_OPTIONS,
        index=get_index(
            AUDIENCE_OPTIONS,
            prefs.preferred_audience
        )
    )

    # ----------------------------------------------------
    # Framework
    # ----------------------------------------------------

    framework = st.sidebar.selectbox(
        "Prompt Framework",
        FRAMEWORK_OPTIONS,
        index=get_index(
            FRAMEWORK_OPTIONS,
            prefs.framework
        )
    )

    # ----------------------------------------------------
    # Response Length
    # ----------------------------------------------------

    response_length = st.sidebar.selectbox(
        "Preferred Response Length",
        LENGTH_OPTIONS,
        index=get_index(
            LENGTH_OPTIONS,
            prefs.preferred_response_length
        )
    )

    # ----------------------------------------------------
    # Include Examples
    # ----------------------------------------------------

    include_examples = st.sidebar.checkbox(
        "Include Examples",
        value=prefs.include_examples
    )

    st.sidebar.divider()

    # ----------------------------------------------------
    # Save Preferences
    # ----------------------------------------------------

    if st.sidebar.button(
        "💾 Save Preferences",
        use_container_width=True
    ):

        new_preferences = UserPreferences(

            preferred_language=language,

            preferred_tone=tone,

            preferred_audience=audience,

            framework=framework,

            preferred_response_length=response_length,

            include_examples=include_examples

        )

        memory.save(new_preferences)

        st.sidebar.success(
            "Preferences saved successfully!"
        )

    # ----------------------------------------------------
    # Clear History
    # ----------------------------------------------------

    if st.sidebar.button(
        "🗑️ Clear History",
        use_container_width=True
    ):

        history.clear()

        st.sidebar.success(
            "History cleared successfully!"
        )

    st.sidebar.divider()

    st.sidebar.info(
        """
**PromptAI Studio**

AI-powered Prompt Engineering Assistant

✔ Prompt Classification

✔ Risk Analysis

✔ Prompt Optimization

✔ Validation

✔ Executive Reporting
"""
    )