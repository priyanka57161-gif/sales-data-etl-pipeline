import pandas as pd
from src.etl_pipeline import transform_data


def test_duplicate_removal():
    data = {
        "order_id": [101, 101],
        "customer_name": ["Ravi", "Ravi"],
        "product": ["Laptop", "Laptop"],
        "quantity": [2, 2],
        "unit_price": [45000, 45000],
        "order_date": ["2026-01-05", "2026-01-05"]
    }

    df = pd.DataFrame(data)
    result = transform_data(df)

    assert len(result) == 1


def test_total_sales_calculation():
    data = {
        "order_id": [102],
        "customer_name": ["Priya"],
        "product": ["Mobile"],
        "quantity": [2],
        "unit_price": [18000],
        "order_date": ["2026-01-06"]
    }

    df = pd.DataFrame(data)
    result = transform_data(df)

    assert result["total_sales"].iloc[0] == 36000
