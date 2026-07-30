"""
=========================================================

History Panel

Displays previous PromptAI Studio executions.

=========================================================
"""

import streamlit as st


def render_history(history_manager):

    st.divider()

    st.header("🕘 Recent History")

    history = history_manager.latest(10)

    if not history:

        st.info("No history available yet.")

        return

    for index, item in enumerate(reversed(history), start=1):

        title = (
            f"{index}. "
            f"{item.get('prompt_type', 'Unknown')} "
            f"• "
            f"{item.get('risk_level', 'Unknown')} "
            f"• "
            f"{item.get('timestamp', '')}"
        )

        with st.expander(title):

            st.markdown("### 📝 Original Prompt")

            st.code(
                item.get("original_prompt", ""),
                language="text"
            )

            st.markdown("### ✨ Optimized Prompt")

            st.code(
                item.get("optimized_prompt", ""),
                language="text"
            )

            col1, col2 = st.columns(2)

            with col1:

                st.metric(
                    "Prompt Type",
                    item.get("prompt_type", "")
                )

            with col2:

                st.metric(
                    "Confidence",
                    f"{item.get('confidence', 0)}%"
                )

            st.markdown("### ⚠ Risk Analysis")

            risk = item.get("risk_level", "Unknown")

            if risk == "Low":
                st.success(risk)
            elif risk == "Medium":
                st.warning(risk)
            else:
                st.error(risk)

            st.write(
                item.get("risk_summary", "")
            )

            st.markdown("### 📈 Quality Analysis")

            st.write(
                item.get("analysis_summary", "")
            )

            st.markdown("### ✅ Validation")

            st.write(
                item.get("validation_summary", "")
            )