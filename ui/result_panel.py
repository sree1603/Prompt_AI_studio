"""
=========================================================

Result Panel

Displays the complete PromptAI Studio analysis.

No AI logic belongs here.

=========================================================
"""

import streamlit as st
import json


def render_results(result: dict):

    st.divider()

    st.header("📊 Analysis Results")

    # ----------------------------------------------------
    # Original Prompt
    # ----------------------------------------------------

    st.subheader("📝 Original Prompt")

    st.code(

        result["context"].user_prompt,

        language="text"

    )

    # ----------------------------------------------------
    # Optimized Prompt
    # ----------------------------------------------------

    st.subheader("✨ Optimized Prompt")

    with st.container(border=True):
        st.markdown(result["context"].optimized_prompt)


    # ----------------------------------------------------
    # Classification
    # ----------------------------------------------------

    st.subheader("🏷 Prompt Classification")

    col1, col2 = st.columns(2)

    with col1:

        st.metric(

            "Prompt Type",

            result["context"].prompt_type

        )

    with col2:

        st.metric(

            "Confidence",

            f'{result["context"].confidence}%'

        )

    # ----------------------------------------------------
    # Risk Analysis
    # ----------------------------------------------------

    st.subheader("⚠ Prompt Risk")

    risk = result["context"].risk_level

    if risk == "Low":

        st.success(f"Risk Level : {risk}")

    elif risk == "Medium":

        st.warning(f"Risk Level : {risk}")

    else:

        st.error(f"Risk Level : {risk}")

    st.write(result["context"].risk_summary)

    # ----------------------------------------------------
    # Quality Analysis
    # ----------------------------------------------------

    st.subheader("📈 Prompt Quality")

    st.write(

        result["context"].analysis_summary

    )

    # ----------------------------------------------------
    # Validation
    # ----------------------------------------------------

    st.subheader("✅ Validation")

    st.write(

        result["context"].validation_summary

    )

    # ----------------------------------------------------
    # Executive Summary
    # ----------------------------------------------------

    st.subheader("📄 Executive Summary")

    report = result["report"]

    st.info(

        report.get(

            "summary",

            "No summary generated."

        )

    )

    # ----------------------------------------------------
    # Download Report
    # ----------------------------------------------------

    st.subheader("💾 Export")

    st.download_button(

        label="Download JSON Report",

        data=json.dumps(
            result["final_report"],
            indent=4,
            ensure_ascii=False
        ),

        file_name="prompt_report.json",

        mime="application/json",

        use_container_width=True

    )