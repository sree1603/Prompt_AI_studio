"""
=========================================================

Input Panel

Handles user prompt input.

Responsibilities

1. Display input area
2. Return user prompt

=========================================================
"""

import streamlit as st


DEFAULT_PROMPT = """Write your prompt here...

Example:
Create a Python function that reads a CSV file, validates missing values,
and generates a summary report.
"""


def render_input_panel():

    st.subheader("📝 Prompt Input")

    prompt = st.text_area(

        label="",

        value="",

        placeholder=DEFAULT_PROMPT,

        height=250,

        key="user_prompt"

    )

    return prompt.strip()