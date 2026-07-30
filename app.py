"""
=========================================================
PromptAI Studio

Main Streamlit Application

Responsibilities

1. Initialize backend
2. Load user preferences
3. Render UI
4. Execute Crew
5. Display results

=========================================================
"""

import streamlit as st

from context_engine.context_manager import ContextManager
from reports.history_manager import HistoryManager
from core.crew import CrewOrchestrator

from ui.sidebar import render_sidebar
from ui.input_panel import render_input_panel
from ui.result_panel import render_results
from ui.history_panel import render_history


# =========================================================
# Page Configuration
# =========================================================

st.set_page_config(
    page_title="PromptAI Studio",
    page_icon="✨",
    layout="wide"
)

# =========================================================
# Initialize Managers
# =========================================================

if "context_manager" not in st.session_state:

    st.session_state.context_manager = ContextManager()

if "history_manager" not in st.session_state:

    st.session_state.history_manager = HistoryManager()

if "crew" not in st.session_state:

    st.session_state.crew = CrewOrchestrator(

        context_manager=st.session_state.context_manager,

        history_manager=st.session_state.history_manager

    )

# =========================================================
# Header
# =========================================================

st.title("✨ PromptAI Studio")

st.caption(
    "Analyze, optimize and validate prompts using CrewAI multi-agent workflows."
)

# =========================================================
# Sidebar
# =========================================================

render_sidebar()

# =========================================================
# Prompt Input
# =========================================================

prompt = render_input_panel()

# =========================================================
# Run Workflow
# =========================================================

if prompt:

    if st.button(
        "🚀 Analyze & Optimize",
        use_container_width=True
    ):

        with st.spinner("Running AI Workflow..."):

            result = st.session_state.crew.run(prompt)

        st.session_state.result = result

# =========================================================
# Results
# =========================================================

if "result" in st.session_state:

    render_results(
        st.session_state.result
    )

# =========================================================
# History
# =========================================================

render_history(
    st.session_state.history_manager
)