# Streamlit-Reporting


# Streamlit Role-Based Reporting Application

This is a Streamlit application with Google/Facebook login and role-based access control (Administrator, Moderator, Viewer) for database reporting.

## Features

1. **Authentication System**
   - Google and Facebook login integration (simulated in demo)
   - Session management
   - User profile handling

2. **Role-Based Access Control**
   - Administrator: Full access to all features, including report configuration and user management
   - Moderator: Access to reports and some configuration options
   - Viewer: Read-only access to reports

3. **Database Reporting**
   - MySQL database integration
   - Report display with data visualization
   - Role-based report filtering

4. **Configuration**
   - Admin panel for configuring reports
   - User role management

## Installation

1. Clone the repository
2. Create and activate a virtual environment:
   ```
   python3 -m venv streamlit_env
   source streamlit_env/bin/activate
   ```

3. Install dependencies:
   ```
   pip install -r requirements_simple.txt
   ```

## Usage

1. Activate the virtual environment:
   ```
   source streamlit_env/bin/activate
   ```

2. Run the application:
   ```
   streamlit run app.py
   ```

3. In the browser, you'll see a login screen. Click on either "Login with Google" or "Login with Facebook" to proceed.

4. After login, you'll be directed to the dashboard based on your role:
   - Administrator: Full access to reports and configuration
   - Moderator: Access to reports and some configuration
   - Viewer: Read-only access to reports

## File Structure

- `app.py` - Main application entry point
- `auth.py` - Authentication logic and OAuth handling
- `config.py` - Configuration settings
- `database.py` - Database connection and query handling
- `user_management.py` - User role management and access control
- `reports.py` - Report generation and display logic
- `requirements_simple.txt` - Simplified dependencies (without Oracle driver)
- `README.md` - This documentation

## Security Notes

This is a demonstration application. In a production environment, ensure:
- HTTPS is used for all communications
- Client secrets are stored securely
- Proper input validation and sanitization
- Session management is secure
- Database connections are properly secured

## Implementation Details

### Authentication
The application implements a basic authentication flow with:
- Session-based user tracking
- OAuth provider integration (Google/Facebook)
- User profile storage in session state

### Role-Based Access Control
Three user roles are implemented:
- **Administrator**: Full access to all features
- **Moderator**: Access to reports and configuration
- **Viewer**: Read-only access to reports

### Database Integration
The application demonstrates database integration with:
- MySQL connection support
- Mock data for demonstration purposes
- Query execution and data display
- Data visualization using Altair

### Reports System
The reporting system includes:
- Role-based report filtering
- Data visualization capabilities
- Configuration options for administrators
- Mock data for demonstration