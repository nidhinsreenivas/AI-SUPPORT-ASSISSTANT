import streamlit as st
import requests
import pandas as pd

API_URL = "http://127.0.0.1:8000"

# ----------------------------------------
# Page Configuration
# ----------------------------------------

st.set_page_config(
    page_title="AI Support Analytics Assistant",
    page_icon="🤖",
    layout="wide"
)

# ----------------------------------------
# Sidebar
# ----------------------------------------

with st.sidebar:
    st.title("🤖 AI Support Analytics")

    st.success("Backend Connected")

    st.markdown("---")

    st.subheader("Features")

    st.write("✅ Natural Language Query")
    st.write("✅ LLM Intent Classification")
    st.write("✅ Ticket Analytics")
    st.write("✅ Anomaly Detection")

    st.markdown("---")

    st.subheader("Sample Questions")

    st.write("• How many open tickets are there?")
    st.write("• Which agent has the lowest customer rating?")
    st.write("• Show category summary")
    st.write("• Detect anomalies")
    st.write("• Average response time")

# ----------------------------------------
# Title
# ----------------------------------------

st.title("🤖 AI Support Analytics Assistant")

st.markdown(
    """
Ask natural language questions about customer support tickets,
analyze ticket metrics, and detect anomalies using AI.
"""
)

# ----------------------------------------
# Load Summary
# ----------------------------------------

try:

    response = requests.get(
        f"{API_URL}/summary",
        timeout=10
    )

    response.raise_for_status()

    summary = response.json()

except Exception:

    st.error(
        "Unable to connect to FastAPI backend.\n\n"
        "Please start the backend using:\n\n"
        "`uvicorn main:app --reload`"
    )

    st.stop()

# ----------------------------------------
# Dashboard Metrics
# ----------------------------------------

col1, col2, col3 = st.columns(3)

with col1:

    st.metric(
        "📄 Total Tickets",
        summary["total_tickets"]
    )

with col2:

    st.metric(
        "📂 Open Tickets",
        summary["open_tickets"]
    )

with col3:

    st.metric(
        "✅ Resolved Tickets",
        summary["resolved_tickets"]
    )

st.divider()

# ----------------------------------------
# AI Question Section
# ----------------------------------------

st.header("💬 Ask the AI Assistant")

question = st.text_input(
    "Enter your question",
    placeholder="Example: How many open tickets are there?"
)

if st.button("🚀 Ask AI", use_container_width=True):

    if not question.strip():
        st.warning("Please enter a question.")

    else:

        with st.spinner("Analyzing your query..."):

            try:

                response = requests.post(
                    f"{API_URL}/query",
                    json={"question": question},
                    timeout=30
                )

                response.raise_for_status()

                result = response.json()

                # AI Answer
                st.success(result["answer"])

                # Show table only when analytics is a list
                analytics = result.get("analytics")

                if isinstance(analytics, list) and len(analytics) > 0:
                    st.subheader("Results")

                    st.dataframe(
                        pd.DataFrame(analytics),
                        use_container_width=True,
                        hide_index=True
                    )

            except Exception as e:
                st.error(f"Error: {e}")

st.divider()

# ----------------------------------------
# Anomaly Detection
# ----------------------------------------

st.header("⚠️ Anomaly Detection")

if st.button("Run Detection", use_container_width=True):

    with st.spinner("Analyzing tickets..."):

        try:

            response = requests.get(
                f"{API_URL}/anomalies",
                timeout=30
            )

            response.raise_for_status()

            anomalies = response.json()

            st.metric(
                "Total Anomalies",
                anomalies["total_anomalies"]
            )

            st.subheader("Breakdown")

            breakdown = pd.DataFrame(
                anomalies["breakdown"].items(),
                columns=["Reason", "Count"]
            )

            # 📊 Bar Chart
            st.bar_chart(
                breakdown.set_index("Reason")
            )

            # 📋 Table
            st.dataframe(
                breakdown,
                use_container_width=True,
                hide_index=True
            )

            # -----------------------------
            # Sample Anomalies
            # -----------------------------

            sample = pd.DataFrame(
            anomalies["sample"]
            )

            st.subheader("Sample Anomalies")

            st.dataframe(
            sample,
            use_container_width=True
            )

            # -----------------------------
            # Download Full Report
             # -----------------------------

            report = requests.get(
                f"{API_URL}/anomalies/report"
            ).json()

            report_df = pd.DataFrame(report)

            csv = report_df.to_csv(index=False).encode("utf-8")

            st.download_button(
                label="📥 Download Full Anomaly Report",
                data=csv,
                file_name="anomaly_report.csv",
                mime="text/csv",
                use_container_width=True
            )
        except Exception as e:

            st.error(str(e))

# ----------------------------------------
# Footer
# ----------------------------------------

st.divider()

st.caption(
    "AI Support Analytics Assistant • Built with FastAPI, Streamlit, Pandas, LangChain and Groq LLM"
)