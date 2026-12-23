
import streamlit as st
import pandas as pd
import database

st.set_page_config(
    page_title="Admin Dashboard",
    page_icon="🔐",
    layout="wide"
)

st.title("🔐 Admin Dashboard")
st.write("Resume Analyzer - Admin Overview")

# Login check

if "user" not in st.session_state or st.session_state.user is None:
    st.warning("Please login first.")
    st.stop()

user = st.session_state.user

if user.get("role") != "admin":
    st.error("Access Denied! Admin only page.")
    st.stop()

# Dashboard metrics
total_users = database.get_total_users()
total_uploads = database.get_total_uploads()
total_analyses = database.get_total_analyses()

col1, col2, col3 = st.columns(3)

col1.metric("👥 Total Users", total_users)
col2.metric("📄 Total Resume Uploads", total_uploads)
col3.metric("📊 Total Analyses", total_analyses)

st.divider()

st.subheader("📋 Resume Upload Records")

records = database.get_all_upload_details()

if records:
    df = pd.DataFrame(
        records,
        columns=["Username", "Email", "Resume File", "Upload Date"]
    )

    st.dataframe(df, use_container_width=True)

    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "⬇️ Download Upload Records",
        csv,
        "resume_upload_records.csv",
        "text/csv"
    )
else:
    st.info("No resume uploads found.")
