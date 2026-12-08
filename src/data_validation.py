import pandas as pd


def validate_sales_data(file_path):
    df = pd.read_csv(file_path)

    print("Starting Data Validation...")

    # Convert numeric columns
    df["quantity"] = pd.to_numeric(
        df["quantity"], errors="coerce"
    )
    df["unit_price"] = pd.to_numeric(
        df["unit_price"], errors="coerce"
    )

    # Check missing values
    missing_values = df.isnull().sum().sum()
    print("\nMissing Values:", missing_values)

    # Check duplicate records
    duplicates = df.duplicated().sum()
    print("Duplicate Records:", duplicates)

    # Validate quantity
    invalid_quantity = (df["quantity"] <= 0).sum()
    print("Invalid Quantity Records:", invalid_quantity)

    # Validate unit price
    invalid_price = (df["unit_price"] <= 0).sum()
    print("Invalid Price Records:", invalid_price)

    # Final validation result
    if all(value == 0 for value in [
        missing_values,
        duplicates,
        invalid_quantity,
        invalid_price
    ]):
        print("\nData Validation Passed!")
    else:
        print("\nData Validation Failed!")


if __name__ == "__main__":
    validate_sales_data("output/cleaned_sales.csv")
    
