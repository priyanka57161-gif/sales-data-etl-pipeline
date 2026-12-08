
import pandas as pd

def validate_sales_data(file_path):
    df = pd.read_csv(file_path)

    print("Starting Data Validation...")

    # Check missing values
    missing_values = df.isnull().sum()
    print("\nMissing Values:")
    print(missing_values)

    # Check duplicate records
    duplicates = df.duplicated().sum()
    print("\nDuplicate Records:", duplicates)

    # Validate quantity
    invalid_quantity = (df["quantity"] <= 0).sum()
    print("Invalid Quantity Records:", invalid_quantity)

    # Validate unit price
    invalid_price = (df["unit_price"] < 0).sum()
    print("Invalid Price Records:", invalid_price)

    if missing_values.sum() == 0 and duplicates == 0:
        print("\nBasic data quality checks passed!")
    else:
        print("\nData quality issues detected!")

if __name__ == "__main__":
    validate_sales_data("data/sales.csv")
  
