
import streamlit as st
import database

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

database.create_tables()

# Custom CSS
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0b1020, #17132d);
    color: white;
}
[data-testid="stSidebar"] {
    background-color: #11152b;
}
h1, h2, h3 {
    color: #c4b5fd !important;
}
div.stButton > button {
    background: #7c3aed;
    color: white;
    border-radius: 10px;
    border: none;
}
[data-testid="stMetric"] {
    background: #202044;
    padding: 18px;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)


# Session state
if "user" not in st.session_state:
    st.session_state.user = None


# Login and Signup
if st.session_state.user is None:

    st.title("🤖 AI-Powered Resume Analyzer")

    st.write("Welcome! Login or create your account.")

    login_tab, signup_tab = st.tabs(
        ["🔐 Login", "📝 Sign Up"]
    )

    with login_tab:

        st.subheader("Login to Your Account")

        email = st.text_input(
            "Email Address",
            key="login_email"
        )

        password = st.text_input(
            "Password",
            type="password",
            key="login_password"
        )

        if st.button("Login", key="login_button"):

            if email.strip() and password:

                user = database.login_user(
                    email.strip(),
                    password
                )

                if user:
                    st.session_state.user = user
                    st.success("Login successful!")
                    st.rerun()

                else:
                    st.error("Invalid email or password.")

            else:
                st.warning("Please enter email and password.")

    with signup_tab:

        st.subheader("Create New Account")

        username = st.text_input(
            "Username",
            key="signup_username"
        )

        new_email = st.text_input(
            "Email Address",
            key="signup_email"
        )

        new_password = st.text_input(
            "Create Password",
            type="password",
            key="signup_password"
        )

        confirm_password = st.text_input(
            "Confirm Password",
            type="password",
            key="confirm_password"
        )

        if st.button("Create Account", key="signup_button"):

            if not username.strip() or not new_email.strip():
                st.warning("Please fill all fields.")

            elif "@" not in new_email or "." not in new_email:
                st.warning("Enter a valid email address.")

            elif len(new_password) < 8:
                st.warning("Password must contain at least 8 characters.")

            elif new_password != confirm_password:
                st.error("Passwords do not match.")

            else:

                success = database.register_user(
                    username.strip(),
                    new_email.strip(),
                    new_password
                )

                if success:
                    st.success(
                        "Account created successfully! Please Login."
                    )
                else:
                    st.error(
                        "Username or Email already exists."
                    )


# Dashboard after login
else:

    user = st.session_state.user

    st.sidebar.title("📄 AI Resume Analyzer")

    st.sidebar.success(
        f"Welcome, {user['username']}!"
    )

    st.sidebar.markdown("---")

    if st.sidebar.button("Logout"):

        st.session_state.user = None
        st.rerun()

    st.title("🤖 AI-Powered Resume Analyzer")

    st.subheader("Smart Resume Analysis & Career Insights")

    st.write(
        "Upload your resume and discover how well "
        "it matches your dream job."
    )

    st.markdown("---")

    history = database.get_analysis_history(user["id"])

    total = len(history)

    average_score = (
        sum(record[0] for record in history) / total
        if total else 0
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("Resumes Analyzed", total)

    col2.metric(
        "Average ATS Score",
        f"{average_score:.2f}%"
    )

    col3.metric("Analysis History", total)

    st.markdown("---")

    st.subheader("🚀 Get Started")

    st.write(
        "Select Resume Analyzer from the sidebar "
        "to analyze your resume."
    )

    st.caption(
        "AI-Powered Resume Analyzer | Python + Streamlit"
    )
