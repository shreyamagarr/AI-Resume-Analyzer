
import hashlib
import database
import streamlit as st
import fitz
import logging

from resume_analyzer import analyze_resume

logger = logging.getLogger(__name__)

# Login protection
if "user" not in st.session_state or st.session_state.user is None:
    st.warning("Please login first.")
    st.stop()

user = st.session_state.user

st.title("📄 AI Resume Analyzer")

st.write(
    "Upload your resume and compare it with "
    "your desired job description."
)

uploaded_file = st.file_uploader(
    "Upload your Resume (PDF)",
    type=["pdf"]
)

if uploaded_file:

    file_bytes = uploaded_file.getvalue()
    upload_hash = hashlib.sha256(file_bytes).hexdigest()
    upload_key = f"last_upload_{user['id']}"

    if st.session_state.get(upload_key) != upload_hash:

        database.save_resume_upload(
            user["id"],
            uploaded_file.name
        )

        st.session_state[upload_key] = upload_hash

        st.success("Resume upload record saved successfully!")

    try:
        pdf_document = fitz.open(
            stream=file_bytes,
            filetype="pdf"
        )

        resume_text = ""

        for page in pdf_document:
            resume_text += page.get_text()

        pdf_document.close()

        if resume_text.strip():

            st.success("Resume uploaded successfully!")

            with st.expander("View Extracted Resume Text"):
                st.text_area(
                    "Resume Content",
                    resume_text,
                    height=200
                )

            st.markdown("---")
            st.subheader("💼 Job Description")

            job_description = st.text_area(
                "Paste your desired Job Description here",
                height=200,
                placeholder="Paste the job requirements here..."
            )

            if st.button("🚀 Analyze My Resume"):

                if not job_description.strip():

                    st.warning("Please enter a Job Description.")

                else:

                    try:
                        with st.spinner("Analyzing your resume..."):

                            result = analyze_resume(
                                resume_text,
                                job_description
                            )

                        st.session_state["resume_text"] = resume_text

                        database.save_analysis(
                            user["id"],
                            result["ats_score"],
                            result["similarity"],
                            result["matched_skills"],
                            result["missing_skills"]
                        )

                        st.success("Analysis saved to database!")

                        st.markdown("---")
                        st.subheader("📊 Resume Analysis Results")

                        col1, col2 = st.columns(2)

                        with col1:
                            st.metric(
                                "Estimated ATS Match Score",
                                f"{result['ats_score']}%"
                            )

                        with col2:
                            st.metric(
                                "Job Description Similarity",
                                f"{result['similarity']}%"
                            )

                        st.progress(
                            int(result["ats_score"])
                        )

                        st.markdown("---")
                        st.subheader("✅ Matched Skills")

                        if result["matched_skills"]:
                            st.write(", ".join(result["matched_skills"]))
                        else:
                            st.info("No matching skills found.")

                        st.subheader("❌ Missing Skills")

                        if result["missing_skills"]:
                            st.write(", ".join(result["missing_skills"]))
                        else:
                            st.success(
                                "All detected job skills are present!"
                            )

                        st.subheader("🧠 All Detected Resume Skills")

                        st.write(
                            ", ".join(result["resume_skills"])
                            or "No skills detected."
                        )

                        st.markdown("---")
                        st.subheader("💡 Improvement Suggestions")

                        if result["missing_skills"]:
                            for skill in result["missing_skills"]:
                                st.write(
                                    f"• Improve your knowledge of {skill}"
                                )
                        else:
                            st.success(
                                "Your detected skills match the job requirements!"
                            )

                        st.success("Analysis completed successfully!")

                    except Exception:
                        logger.exception("Resume analysis failed")
                        st.error(
                            "Analysis failed. Please check your inputs "
                            "and try again."
                        )

        else:
            st.warning("No readable text found in this PDF.")

    except Exception:
        logger.exception("PDF extraction failed")
        st.error("Unable to read this PDF. Please try another file.")

else:
    st.info("Please upload a PDF resume to begin.")
