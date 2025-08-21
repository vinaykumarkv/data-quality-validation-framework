import pandas as pd
from src.data_loader import load_data

def test_fact_sales_schema():
    df = load_data("fact_sales.csv")
    expected_columns = [
        "prescription_id", "patient_id", "doctor_id",
        "drug_id", "quantity", "sales_amount"
    ]
    assert list(df.columns) == expected_columns, "Schema does not match expected"
