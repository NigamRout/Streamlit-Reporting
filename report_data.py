import os
import pandas as pd
import streamlit as st
import mysql.connector
from dotenv import load_dotenv


# Load environment variables
load_dotenv()

def get_db_connection():
    """
    Create and return a database connection
    In a real application, this would connect to MySQL or Oracle
    For demo purposes, we'll simulate database connections
    """
    # This would be implemented with actual database connections
    # For MySQL:
    # import mysql.connector
    # connection = mysql.connector.connect(
    #     host=os.getenv('DB_HOST'),
    #     user=os.getenv('DB_USER'),
    #     password=os.getenv('DB_PASSWORD'),
    #     database=os.getenv('DB_NAME')
    # )

    # For Oracle:
    # import cx_Oracle
    # connection = cx_Oracle.connect(
    #     user=os.getenv('DB_USER'),
    #     password=os.getenv('DB_PASSWORD'),
    #     dsn=os.getenv('DB_DSN')
    # )

    # return {"type": "mock_connection"}

    host        = "localhost"
    username    = "root"
    password    = "root_secret_password"
    database    = "hr"
    conn        = None

    try:
        conn = mysql.connector.connect(host=host, user=username, password=password, database=database)
    except mysql.connector.Error as err:
        print(f"Error connecting to MySQL: {err}")
    except Exception as err:
        print(f"Error in to MySQL Conn: {err}")

    return conn

    
 


    

def execute_query(query, params=None):
    """
    Execute a database query and return results
    In a real application, this would execute actual SQL queries
    """
    # This would be implemented with actual database query execution
    # For demo purposes, we'll return mock data

    # Mock data for demonstration
    mock_data = {
        "SELECT * FROM sales": 
        [
            {"id": 1, "product": "Product A", "amount": 1000, "date": "2023-01-01"},
            {"id": 2, "product": "Product B", "amount": 1500, "date": "2023-01-02"},
            {"id": 3, "product": "Product C", "amount": 2000, "date": "2023-01-03"},
            {"id": 4, "product": "Product D", "amount": 7000, "date": "2023-01-03"},
            {"id": 5, "product": "Product E", "amount": 1200, "date": "2023-01-03"}
        ],
        "SELECT * FROM users": 
        [
            {"id": 1, "name": "Nigam Rout", "email": "nrout@example.com", "role": "Administrator"},
            {"id": 2, "name": "Harsh Smith", "email": "harsh@example.com", "role": "Moderator"},
            {"id": 3, "name": "Raju Johnson", "email": "raju@example.com", "role": "Viewer"}
        ]
    }

    # return mock_data.get(query, [])

    conn = get_db_connection()

    try:
        # Create a cursor object
        cursor = conn.cursor()

        # Execute the query and store the results
        cursor.execute(query)

        columns = (desc[0] for desc in cursor.description)
        all_rows = cursor.fetchall()

        print(columns)

        print(all_rows)

        merged_data = [columns] + all_rows        #list(zip(columns, *all_rows))
        print(merged_data)

        results_df = pd.DataFrame(merged_data)

    except mysql.connector.Error as err:
        print(f"Error executing query: {err}")
        return None      
    except Exception as err:
        print(f"Error executing SQL: {err}")
    finally:
        # Close the connection
        cursor.close()
        conn.close()

    return results_df
    

def get_reports_data():
    """Get report data for display"""
    # This would fetch actual report data from the database
    # For demo purposes, we'll return mock data
    # return execute_query("SELECT * FROM sales")
    query = "SELECT * FROM employees"
    return execute_query(query)

def get_user_data():
    """Get user data for display"""
    # This would fetch actual user data from the database
    # For demo purposes, we'll return mock data
    query = "SELECT * FROM jobs"
    return execute_query(query)

def get_employee_data():
    """Get emplyee data for display"""
    query = "SELECT * FROM employees"
    return execute_query(query)

def get_report_config():
    """Get current report configuration"""
    # In a real app, this would fetch configuration from database
    return {
        "report1": {"name": "Sales Report", "access": ["Administrator", "Moderator", "Viewer"]},
        "report2": {"name": "User Report", "access": ["Administrator", "Moderator"]}
    }

def update_report_config(report_id, config):
    """Update report configuration"""
    # In a real app, this would update configuration in database
    st.success(f"Report {report_id} configuration updated successfully")


