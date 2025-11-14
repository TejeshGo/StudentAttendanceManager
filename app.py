import streamlit as st
from modules.data_loader import load_data
from modules.analytics import calculate_attendance, find_defaulters
from modules.visualizer import plot_attendance, plot_defaulters
from modules.report_generator import create_pdf

# ------------------------------
# Global App Header
# ------------------------------
st.set_page_config(page_title="Attendance Manager", layout="wide")
st.markdown(
    """
    <h1 style='text-align: center; color: #2C3E50;'>
        🎓 Student Attendance Manager
    </h1>
    <hr style='margin-top: -10px;'>
    """,
    unsafe_allow_html=True
)

# ------------------------------
# Initialize Session State for Login
# ------------------------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "login_error" not in st.session_state:
    st.session_state.login_error = False

# ------------------------------
# Login Page
# ------------------------------
if not st.session_state.logged_in:
    col1, col2 = st.columns([2, 1])  # Right-side login form
    with col2:
        st.subheader("🔐 Login")
        username = st.text_input("Username", key="username_input", max_chars=20)
        password = st.text_input("Password", type="password", key="password_input", max_chars=20)

        if st.button("Login"):
            username_clean = username.strip()
            password_clean = password.strip()
            # Hardcoded credentials for demo
            if username_clean == "admin" and password_clean == "admin123":
                st.session_state.logged_in = True
                st.session_state.login_error = False
                st.success(f"Welcome, {username_clean} 👋")
                st.rerun()
            else:
                st.session_state.login_error = True

        if st.session_state.login_error:
            st.error("❌ Invalid username or password")
    st.stop()  # Stop app until login

else:
    # ------------------------------
    # Logout Button
    # ------------------------------
    if st.sidebar.button("🚪 Logout"):
        for key in ["logged_in", "username_input", "password_input", "login_error"]:
            if key in st.session_state:
                del st.session_state[key]
        st.success("Logged out successfully.")
        st.rerun()

# ------------------------------
# Sidebar Upload
# ------------------------------
st.sidebar.title("📂 Upload Attendance File")
uploaded_file = st.sidebar.file_uploader("Upload CSV/Excel", type=["csv", "xlsx"])

if uploaded_file:
    df = load_data(uploaded_file)
    attendance_summary = calculate_attendance(df)

    # Menu only after upload
    menu = st.sidebar.radio("Choose Action", ["Dashboard", "Defaulters", "Generate PDF Report"])

    # ------------------------------
    # Dashboard
    # ------------------------------
    if menu == "Dashboard":
        st.markdown(
            "<h3 style='color:#2C3E50;'>📊 Student Attendance Dashboard</h3>",
            unsafe_allow_html=True
        )
        st.dataframe(attendance_summary)
        st.plotly_chart(plot_attendance(attendance_summary), use_container_width=True)

    # ------------------------------
    # Defaulters
    # ------------------------------
    elif menu == "Defaulters":
        st.markdown(
            "<h3 style='color:#C0392B;'>⚠️ Defaulters (<75%)</h3>",
            unsafe_allow_html=True
        )
        defaulters = find_defaulters(attendance_summary)
        if defaulters.empty:
            st.success("✅ No defaulters.")
        else:
            st.dataframe(defaulters)
            st.plotly_chart(plot_defaulters(defaulters), use_container_width=True)

    # ------------------------------
    # Generate PDF Report
    # ------------------------------
    elif menu == "Generate PDF Report":
        st.markdown(
            "<h3 style='color:#2C3E50;'>📑 Download Attendance Report</h3>",
            unsafe_allow_html=True
        )
        defaulters = find_defaulters(attendance_summary)
        pdf = create_pdf(attendance_summary, defaulters)
        st.download_button(
            "📥 Download Report",
            data=pdf,
            file_name="attendance_report.pdf",
            mime="application/pdf"
        )

else:
    st.info("👆 Upload a CSV or Excel file to continue.")

