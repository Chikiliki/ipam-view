import streamlit as st

from src.database import create_database
from src.auth import check_login

create_database()

st.set_page_config(
    page_title="IPAM-VIEW",
    page_icon="📦",
    layout="wide"
)

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "role" not in st.session_state:
    st.session_state.role = None


if not st.session_state.logged_in:

    st.title("🔐 IPAM-VIEW Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):

        role = check_login(username, password)

        if role:
            st.session_state.logged_in = True
            st.session_state.role = role
            st.success(f"Login successful as {role}")
            st.rerun()
        else:
            st.error("Invalid username or password.")

else:

    st.sidebar.success(f"Logged in as: {st.session_state.role}")

    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.session_state.role = None
        st.rerun()

    st.title("📦 IPAM-VIEW")

    st.subheader("AI Predictive Analytics for Inventory Management")

    st.markdown("""
Welcome to **IPAM-VIEW**.

Use the navigation menu on the left to access:

- 📊 Dashboard
- 📦 Inventory Management
- 📈 Demand Forecasting
- ⚠ Inventory Alerts
- 📉 Model Evaluation
- 📄 Reports
""")

    st.success("System initialized successfully.")