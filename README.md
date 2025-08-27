# ETL Project - Top Products Analysis

This project performs Extract, Transform, Load (ETL) operations on sales data using Apache Spark and PostgreSQL. It analyzes sales data to find the top 5 best-selling products in North America and stores the results in a PostgreSQL database.

## Project Overview

The ETL pipeline:
1. **Extract**: Reads sales data from a CSV file (`orders.csv`)
2. **Transform**: Filters data for North America region, groups by product, calculates total sales, and gets top 5 products
3. **Load**: Stores the processed results in a PostgreSQL database

## Prerequisites

Before running this project, ensure you have the following installed:

### Software Requirements
- **Python 3.7+**
- **Apache PySpark**
- **PostgreSQL** (running locally or remotely accessible)


### PostgreSQL Setup
1. Install PostgreSQL from https://www.postgresql.org/download/
2. Create a database and user (or use the default `postgres` database)
3. Ensure PostgreSQL is running on `localhost:5432` (or update `config.py` with your settings)

## Installation Steps

### 1. Clone/Download the Project
```bash
# If using git
git clone <repository-url>
cd ETL

# Or download and extract the project files
```

### 2. Create Virtual Environment (Recommended)
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows
venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate
```

### 3. Install Python Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Database Settings
Edit `config.py` to match your PostgreSQL configuration:

```python
POSTGRES_CONFIG = {
    "host": "localhost",          # Your PostgreSQL host
    "port": "5432",              # Your PostgreSQL port
    "database": "postgres",      # Your database name
    "user": "postgres",          # Your username
    "password": "your_password", # Your password
    "driver": "org.postgresql.Driver",
    "url": "jdbc:postgresql://localhost:5432/postgres"
}
```

### 5. Download PostgreSQL JDBC Driver and Setup Database
```bash
python setup_postgres.py
```

This script will:
- Download the PostgreSQL JDBC driver (`postgresql-42.7.3.jar`)
- Create the required database table structure

## Running the ETL Pipeline

### Option 1: Run the Complete Pipeline
```bash
python main.py
```

### Option 2: Step-by-Step Execution

1. **Setup database and download dependencies:**
   ```bash
   python setup_postgres.py
   ```

2. **Run the main ETL process:**
   ```bash
   python main.py
   ```

## Expected Output

When you run the pipeline successfully, you should see:

1. **Spark DataFrame Output**: Top 5 products in North America by sales
2. **Database Confirmation**: Message confirming data was written to PostgreSQL
3. **Verification**: Display of data read back from the PostgreSQL table

Example output:
```
+-------------+-----------+
|Product_Name|Total_Sales|
+-------------+-----------+
|       Laptop|       3500|
|      Monitor|        400|
|   Headphones|        450|
|     Keyboard|        150|
+-------------+-----------+

Writing data to PostgreSQL...
Data successfully written to PostgreSQL table: best_selling_north_america

Verifying data in PostgreSQL:
+-------------+-----------+
|Product_Name|Total_Sales|
+-------------+-----------+
|       Laptop|       3500|
|      Monitor|        400|
|   Headphones|        450|
|     Keyboard|        150|
+-------------+-----------+
```

## Project Structure

```
ETL/
├── main.py                    # Main ETL pipeline script
├── config.py                  # Database and configuration settings
├── setup_postgres.py          # Setup script for database and driver
├── test_postgres.py          # PostgreSQL connection testing (optional)
├── orders.csv                # Sample sales data
├── requirements.txt          # Python dependencies
├── postgresql-42.7.3.jar    # PostgreSQL JDBC driver (downloaded by setup)
├── README.md                 # This file
└── __pycache__/              # Python cache files
```


   ```

### Using Different Data Sources
To use different CSV files or data sources:

1. Update the file path in `main.py`
2. Adjust the schema if column names differ
3. Modify transformations as needed

## Dependencies

- **pyspark**: Apache Spark for Python
- **psycopg2-binary**: PostgreSQL adapter for Python
- **postgresql-42.7.3.jar**: PostgreSQL JDBC driver

## License

This project is for educational/demonstration purposes.


