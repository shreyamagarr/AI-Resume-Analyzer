
import streamlit as st
import pandas as pd
import database

st.set_page_config(
    page_title="Analysis History",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Analysis History & Analytics")
st.write("Track and analyze your previous resume results.")

if "user" not in st.session_state or st.session_state.user is None:
    st.warning("Please login first.")
    st.stop()

user = st.session_state.user
history = database.get_analysis_history(user["id"])

if not history:
    st.info("No analysis history found.")
else:
    df = pd.DataFrame(
        history,
        columns=[
            "ATS Score",
            "Similarity",
            "Matched Skills",
            "Missing Skills",
            "Date"
        ]
    )

    df["ATS Score"] = pd.to_numeric(df["ATS Score"])
    df["Similarity"] = pd.to_numeric(df["Similarity"])

    st.subheader("📈 Performance Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Analyses", len(df))
    col2.metric("Average ATS Score", f"{df['ATS Score'].mean():.2f}%")
    col3.metric("Average Similarity", f"{df['Similarity'].mean():.2f}%")

    st.divider()

    st.subheader("📊 ATS Score Chart")
    st.bar_chart(df["ATS Score"])

    st.subheader("📉 Similarity Score Chart")
    st.line_chart(df["Similarity"])

    st.divider()

    st.subheader("📋 Analysis Records")
    st.dataframe(df, use_container_width=True, hide_index=True)

    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="⬇️ Download Analysis History (CSV)",
        data=csv,
        file_name="resume_analysis_history.csv",
        mime="text/csv"
    )

st.caption("AI Resume Analyzer | Analytics Dashboard")
