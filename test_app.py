#!/usr/bin/env python3
"""
Simple test to verify our Streamlit application components work correctly.
"""

import sys
import os

# Add the current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_imports():
    """Test that all modules can be imported"""
    try:
        import app
        import auth
        import Claude_Local_Test.user_mgmt as user_mgmt
        import Claude_Local_Test.report_data as report_data
        import Claude_Local_Test.report_view as report_view
        print("✅ All modules imported successfully")
        return True
    except Exception as e:
        print(f"❌ Import failed: {e}")
        return False

def test_user_management():
    """Test user management functions"""
    try:
        from Claude_Local_Test.user_mgmt import get_user_role, is_admin, is_moderator, is_viewer
        # Test with demo users
        role = get_user_role("admin@example.com")
        print(f"Admin role: {role}")
        print(f"Is admin: {is_admin()}")
        print("✅ User management test passed")
        return True
    except Exception as e:
        print(f"❌ User management test failed: {e}")
        return False

def test_database_functions():
    """Test database functions"""
    try:
        from Claude_Local_Test.report_data import get_reports_data, get_user_data
        # Test data retrieval
        reports_data = get_reports_data()
        users_data = get_user_data()
        print(f"Reports data: {len(reports_data)} records")
        print(f"Users data: {len(users_data)} records")
        print("✅ Database functions test passed")
        return True
    except Exception as e:
        print(f"❌ Database functions test failed: {e}")
        return False

if __name__ == "__main__":
    print("Testing Streamlit application components...")
    print("=" * 50)

    success = True
    success &= test_imports()
    success &= test_user_management()
    success &= test_database_functions()

    print("=" * 50)
    if success:
        print("🎉 All tests passed!")
        sys.exit(0)
    else:
        print("💥 Some tests failed!")
        sys.exit(1)