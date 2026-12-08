
import pandas as pd
import os

# Define file paths
INPUT_FILE = "data/sales.csv"
OUTPUT_FILE = "output/cleaned_sales.csv"

def extract_data():
    """Extract sales data from CSV."""
    print("Extracting sales data...")
    return pd.read_csv(INPUT_FILE)


def transform_data(df):
    """Clean and transform sales data."""
    print("Transforming sales data...")

    # Remove duplicate records
    df = df.drop_duplicates()

    # Handle missing values
    df = df.dropna()

    # Calculate total sales
    df["total_sales"] = df["quantity"] * df["unit_price"]

    return df


def load_data(df):
    """Load cleaned data into output CSV."""
    print("Loading processed data...")

    os.makedirs("output", exist_ok=True)
    df.to_csv(OUTPUT_FILE, index=False)

    print("Data successfully loaded!")


def run_pipeline():
    df = extract_data()
    cleaned_df = transform_data(df)
    load_data(cleaned_df)

    print("ETL Pipeline completed successfully!")
    print(cleaned_df.head())


if __name__ == "__main__":
    run_pipeline()
  
