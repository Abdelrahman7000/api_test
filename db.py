# db.py
# This file handles the database connection.
import pyodbc
import os

def get_connection():
    """
    Establishes and returns a database connection.
    This is used as a dependency in the routers.
    """
    try:
        conn = pyodbc.connect(
            f"DRIVER={{ODBC Driver 17 for SQL Server}};"
            f"SERVER={os.getenv('DB_SERVER')};"
            f"DATABASE={os.getenv('DB_NAME')};"
            f"UID={os.getenv('DB_USER')};"
            f"PWD={os.getenv('DB_PASSWORD')}"
        )
        return conn
    except Exception as e:
        # Raise an exception if the connection fails.
        raise HTTPException(status_code=500, detail=f"Database connection error: {e}")

