# Configuration for loading data in PostgreSQL

# PostgreSQL connection configuration
POSTGRES_CONFIG = {
    "host": "localhost",          # Change to your PostgreSQL host
    "port": "5432",              # Change to your PostgreSQL port
    "database": "postgres",   # Change to your database name
    "user": "postgres",          # Change to your username
    "password": "rajib",      # Change to your password
    "driver": "org.postgresql.Driver",
    "url": "jdbc:postgresql://localhost:5432/postgres"  # JDBC URL
}

# Table configuration
TABLE_NAME = "best_selling_north_america"

# JDBC JAR path (you'll need to download the PostgreSQL JDBC driver)
POSTGRES_JAR_PATH = "postgresql-42.7.3.jar"  # Update this path as needed
