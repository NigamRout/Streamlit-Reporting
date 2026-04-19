import streamlit as st

# In a real application, this would be stored in a database
# For demo purposes, we'll use in-memory storage
USERS = {
    "admin@example.com": {"name": "Admin User", "email": "admin@example.com", "role": "Administrator"},
    "moderator@example.com": {"name": "Moderator User", "email": "moderator@example.com", "role": "Moderator"},
    "viewer@example.com": {"name": "Viewer User", "email": "viewer@example.com", "role": "Viewer"}
}

ROLES = {
    "Administrator": {
        "permissions": ["view_all_reports", "configure_reports", "edit_users", "manage_system"]
    },
    "Moderator": {
        "permissions": ["view_all_reports", "configure_reports", "edit_reports"]
    },
    "Viewer": {
        "permissions": ["view_reports"]
    }
}

def get_user_role(email):
    """Get user role from email"""
    user = USERS.get(email)
    return user.get("role") if user else None

def check_access(required_permission):
    """Check if current user has required permission"""
    if not st.session_state.get('authenticated', False):
        return False

    user = st.session_state.get('user')
    if not user:
        return False

    role = user.get('role')
    if not role:
        return False

    permissions = ROLES.get(role, {}).get('permissions', [])
    return required_permission in permissions

def get_current_user():
    """Get current user information"""
    return st.session_state.get('user')

def get_user_permissions():
    """Get permissions for current user"""
    user = get_current_user()
    if not user:
        return []

    role = user.get('role')
    return ROLES.get(role, {}).get('permissions', [])

def is_admin():
    """Check if current user is administrator"""
    user = get_current_user()
    return user and user.get('role') == 'Administrator'

def is_moderator():
    """Check if current user is moderator"""
    user = get_current_user()
    return user and user.get('role') == 'Moderator'

def is_viewer():
    """Check if current user is viewer"""
    user = get_current_user()
    return user and user.get('role') == 'Viewer'