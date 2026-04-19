import streamlit as st
import pandas as pd
import altair as alt
from report_data import get_reports_data, get_user_data, get_report_config, update_report_config
from user_mgmt import get_current_user, is_admin, is_moderator, is_viewer

def display_reports():
    """Display reports based on user role"""
    st.header("Reports Dashboard")

    # Get user role
    user = get_current_user()
    if not user:
        st.error("User not found")
        return

    role = user.get('role')

    # Get report data
    reports_data = get_reports_data()
    users_data = get_user_data()

    # Convert to DataFrames
    df_reports = pd.DataFrame(reports_data)
    df_users = pd.DataFrame(users_data)

    # Display different reports based on role
    if role == "Administrator":
        st.subheader("Sales Report (Administrator View)")
        st.dataframe(df_reports)

        st.subheader("User Management")
        st.dataframe(df_users)

        # Chart visualization
        if not df_reports.empty:
            chart = alt.Chart(df_reports).mark_bar().encode(
                x='product',
                y='amount',
                color='product'
            ).properties(title='Sales by Product')
            st.altair_chart(chart, width=1600)

    elif role == "Moderator":
        st.subheader("Sales Report (Moderator View)")
        st.dataframe(df_reports)

        # Chart visualization
        if not df_reports.empty:
            chart = alt.Chart(df_reports).mark_bar().encode(
                x='product',
                y='amount',
                color='product'
            ).properties(title='Sales by Product')
            st.altair_chart(chart, width=1024)

    else:  # Viewer
        st.subheader("Sales Report (Viewer View)")
        st.dataframe(df_reports)

        # Chart visualization
        if not df_reports.empty:
            chart = alt.Chart(df_reports).mark_bar().encode(
                x='product',
                y='amount',
                color='product'
            ).properties(title='Sales by Product')
            st.altair_chart(chart, width=1024)

def configure_reports():
    """Allow administrators to configure reports"""
    if not is_admin():
        st.error("Access denied. Administrator privileges required.")
        return

    st.header("Report Configuration")

    # Get current report configuration
    config = get_report_config()

    # Display configuration options
    for report_id, report_info in config.items():
        st.subheader(f"Configure {report_info['name']}")

        # Show access permissions
        access = st.multiselect(
            f"Select roles that can access {report_info['name']}",
            ["Administrator", "Moderator", "Viewer"],
            default=report_info['access']
        )

        if st.button(f"Update {report_info['name']}"):
            update_report_config(report_id, {"access": access})
            st.success(f"{report_info['name']} updated successfully")

def create_new_report():
    """Allow administrators to create new reports"""
    if not is_admin():
        st.error("Access denied. Administrator privileges required.")
        return

    st.header("Create New Report")

    report_name = st.text_input("Report Name")
    report_type = st.selectbox("Report Type", ["Sales", "User Activity", "Inventory"])

    if st.button("Create Report"):
        st.success(f"Report '{report_name}' created successfully")
        # In a real app, this would create the report in the database

def manage_user_access():
    """Allow administrators to manage user access"""
    if not is_admin():
        st.error("Access denied. Administrator privileges required.")
        return

    st.header("User Access Management")

    # Get user data
    users_data = get_user_data()
    df_users = pd.DataFrame(users_data)

    st.dataframe(df_users)

    # Allow role changes
    user_to_update = st.selectbox("Select user to update", df_users['name'].tolist())

    if user_to_update:
        new_role = st.selectbox("New Role", ["Administrator", "Moderator", "Viewer"])
        if st.button("Update Role"):
            st.success(f"Role updated for {user_to_update}")
            # In a real app, this would update the user's role in the database