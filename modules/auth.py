import streamlit as st

# Hardcoded credentials
USER_CREDENTIALS = {
    "admin": "admin123",
    "teacher": "teacher123",
    "student": "student123"
}

def login():
    """Login function"""
    if "logged_in" not in st.session_state:
        st.session_state.logged_in = False
    if "login_error" not in st.session_state:
        st.session_state.login_error = False

    st.subheader("🔐 Login")

    # Show form only if not logged in
    if not st.session_state.logged_in:
        if "username_input" not in st.session_state:
            st.session_state.username_input = ""
        if "password_input" not in st.session_state:
            st.session_state.password_input = ""

        username = st.text_input("Username", key="username_input")
        password = st.text_input("Password", type="password", key="password_input")

        if st.button("Login"):
            username_clean = username.strip()
            password_clean = password.strip()

            if username_clean in USER_CREDENTIALS and USER_CREDENTIALS[username_clean] == password_clean:
                st.session_state.logged_in = True
                st.session_state.username = username_clean
                st.session_state.login_error = False
                st.success(f"Welcome, {username_clean} 👋")
                st.rerun()
            else:
                st.session_state.login_error = True

        if st.session_state.login_error:
            st.error("❌ Invalid username or password")

    return st.session_state.get("logged_in", False)


def logout():
    """Logout function"""
    if st.sidebar.button("🚪 Logout"):
        for key in ["logged_in", "username", "login_error", "username_input", "password_input"]:
            if key in st.session_state:
                del st.session_state[key]
        st.success("Logged out successfully.")
        st.rerun()

