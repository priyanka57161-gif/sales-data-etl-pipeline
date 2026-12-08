
# End-to-End Sales Data ETL Pipeline

## Project Overview
This project demonstrates an end-to-end data engineering workflow using Python, SQL, and PySpark. It processes raw sales data through data ingestion, cleaning, transformation, validation, and analysis.

## Technologies Used
- Python
- Pandas
- PySpark
- SQL
- Pytest
- Git and GitHub
- GitHub Actions

## Key Features
- Extract sales data from CSV files.
- Clean and transform raw datasets.
- Remove duplicate records.
- Handle missing values.
- Calculate total sales revenue.
- Perform data quality validation.
- Process large datasets using PySpark.
- Generate product-wise sales summaries.
- Perform SQL-based data analysis.
- Automate unit testing using GitHub Actions.

## Project Structure

sales-data-etl-pipeline/
- data/
  - sales.csv
- src/
  - etl_pipeline.py
  - data_validation.py
  - pyspark_processing.py
- sql/
  - sales_analysis.sql
- tests/
  - test_etl_pipeline.py
- .github/
  - workflows/
    - python-tests.yml
- requirements.txt

## ETL Workflow

1. Extract: Read raw sales data from CSV files.
2. Transform: Clean records, remove duplicates, and calculate sales.
3. Validate: Check missing values, duplicate records, and invalid data.
4. Load: Export processed data into CSV output files.
5. Analyze: Generate sales summaries using SQL and PySpark.

## Installation

Install the required dependencies:

pip install -r requirements.txt

## Execution

Run the Python ETL pipeline:

python src/etl_pipeline.py

Run data validation:

python src/data_validation.py

Run PySpark processing:

python src/pyspark_processing.py

Run unit tests:

python -m pytest tests/ -v

## Automated Testing

GitHub Actions is configured to automatically execute unit tests whenever code is pushed or a pull request is created.

## Expected Outcomes

- Cleaned sales datasets.
- Calculated sales revenue.
- Product-wise sales summaries.
- Data quality validation results.
- Automated test execution.

## Project Objective

To demonstrate practical knowledge of data engineering concepts, ETL pipeline development, Python programming, SQL operations, PySpark processing, data validation, and automated testing.
