import streamlit as st
import pandas as pd
from auth import authenticate_user, logout_user
from user_mgmt import get_user_role, check_access
from report_data import get_db_connection, get_employee_data
from report_view import display_reports, configure_reports

# Initialize session state
if 'authenticated' not in st.session_state: st.session_state.authenticated = False
if 'user' not in st.session_state: st.session_state.user = None

# Main application
def main():
    st.title("Role-Based Reporting Application")
    

    # Check if user is authenticated
    if not st.session_state.authenticated:
        # Show login page
        st.header("Login")
        st.write("Please login with Google or Facebook to continue")

        col1, col2, col3, col4 = st.columns([1, 1, 1, 1])
        with col1:
            # Login buttons
            if st.button("Login with Google"):
                # In a real app, this would redirect to Google OAuth
                st.info("Google OAuth would redirect here in a real application")
                # For demo purposes, we'll simulate login
                st.session_state.authenticated = True
                st.session_state.user = {"name": "Demo A User", "email": "demo@example.com", "role": "Administrator"}
                st.rerun()

        with col2:
            if st.button("Login with Facebook"):
                # In a real app, this would redirect to Facebook OAuth
                st.info("Facebook OAuth would redirect here in a real application")
                # For demo purposes, we'll simulate login
                st.session_state.authenticated = True
                st.session_state.user = {"name": "Demo M User", "email": "demo@example.com", "role": "Moderator"}
                st.rerun()

        with col3:
            if st.button("Login with Other"):
                # In a real app, this would redirect to Custom OAuth
                st.info("Custom OAuth would redirect here in a real application")
                # For demo purposes, we'll simulate login
                st.session_state.authenticated = True
                st.session_state.user = {"name": "Demo V User", "email": "demo@example.com", "role": "Viewer"}
                st.rerun()

        st.stop()


    # User is authenticated, show main app
    st.sidebar.header(f"Welcome, {st.session_state.user['name']}")
    st.sidebar.write(f"Role: {st.session_state.user['role']}")

    if st.sidebar.button("Logout"):
        logout_user()
        st.rerun()

    # Navigation based on user role
    user_role = st.session_state.user['role']

    if user_role == "Administrator":
        st.sidebar.title("Admin Panel")
        admin_option = st.sidebar.selectbox("Select Option", ["View Reports", "Configure Reports"])

        if admin_option == "View Reports": display_reports()
        elif admin_option == "Configure Reports": configure_reports()

    elif user_role == "Moderator":
        st.sidebar.title("Moderator Panel")
        moderator_option = st.sidebar.selectbox("Select Option", ["View Reports", "Edit Reports"])

        if moderator_option == "View Reports": display_reports()
        elif moderator_option == "Edit Reports":
            st.write("Moderator report editing functionality would be here")

    else:  # Viewer
        # st.sidebar.title("Viewer Panel")
        st.write("Viewer reports would be displayed here")
        st.dataframe(get_employee_data())
        # display_reports()

        


if __name__ == "__main__":
    main()