"""
Setup script to download PostgreSQL JDBC driver and create database table
"""
import urllib.request
import os
import psycopg2
from psycopg2 import sql
import config

def download_postgres_driver():
    """Download PostgreSQL JDBC driver"""
    driver_url = "https://jdbc.postgresql.org/download/postgresql-42.7.3.jar"
    driver_path = config.POSTGRES_JAR_PATH
    
    if not os.path.exists(driver_path):
        print(f"Downloading PostgreSQL JDBC driver to {driver_path}...")
        try:
            urllib.request.urlretrieve(driver_url, driver_path)
            print("PostgreSQL JDBC driver downloaded successfully!")
        except Exception as e:
            print(f"Error downloading driver: {e}")
            print("Please download manually from: https://jdbc.postgresql.org/download/")
    else:
        print("PostgreSQL JDBC driver already exists.")

def create_database_and_table():
    """Create database and table if they don't exist"""
    try:
        # Connect to PostgreSQL (connect to default 'postgres' database first)
        conn = psycopg2.connect(
            host=config.POSTGRES_CONFIG["host"],
            port=config.POSTGRES_CONFIG["port"],
            user=config.POSTGRES_CONFIG["user"],
            password=config.POSTGRES_CONFIG["password"],
            database=config.POSTGRES_CONFIG["database"]
        )
        conn.autocommit = True  # Enable autocommit mode
        cursor = conn.cursor()  # It creates a cursor object to interact with the database

        # Create database if it doesn't exist
        database_name = config.POSTGRES_CONFIG["database"]
        cursor.execute(f"SELECT 1 FROM pg_database WHERE datname = '{database_name}'")
        if not cursor.fetchone():
            cursor.execute(sql.SQL("CREATE DATABASE {}").format(sql.Identifier(database_name)))
            print(f"Database '{database_name}' created successfully!")
        else:
            print(f"Database '{database_name}' already exists.")
        
        
        # Create table if it doesn't exist
        create_table_query = f"""
        CREATE TABLE IF NOT EXISTS {config.TABLE_NAME} (
            Product_Name VARCHAR(255),
            Total_Sales BIGINT
        );
        """
        cursor.execute(create_table_query) # execute create table query
        conn.commit() # Commit the transaction
        print(f"Table '{config.TABLE_NAME}' is ready!")
        
        cursor.close()
        conn.close()
        
    except Exception as e:
        print(f"Error setting up database: {e}")
        print("Please ensure PostgreSQL is running and credentials are correct.")

if __name__ == "__main__":
    print("Setting up PostgreSQL for ETL pipeline...")
    download_postgres_driver()
    create_database_and_table()
    print("\nSetup complete! You can now run main.py")
