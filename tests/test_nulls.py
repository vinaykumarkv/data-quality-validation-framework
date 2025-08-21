from src.data_loader import load_data

def test_no_nulls_in_primary_keys():
    df = load_data("fact_sales.csv")
    assert df["prescription_id"].notnull().all(), "Nulls found in prescription_id"
