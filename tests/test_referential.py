from src.data_loader import load_data

def test_patient_id_referential_integrity():
    fact = load_data("fact_sales.csv")
    dim_patients = load_data("dim_patients.csv")
    valid_ids = set(dim_patients["patient_id"])
    invalids = fact.loc[~fact["patient_id"].isin(valid_ids)]
    error_rate = len(invalids) / len(fact)
    assert error_rate < 0.01, f"Too many invalid patient_id values: {invalids['patient_id'].tolist()}"


def test_doctor_id_referential_integrity():
    fact = load_data("fact_sales.csv")
    dim_doctors = load_data("dim_doctors.csv")
    valid_ids = set(dim_doctors["doctor_id"])
    invalids = fact.loc[~fact["doctor_id"].isin(valid_ids)]
    assert invalids.empty, f"Invalid doctor_id found: {invalids['doctor_id'].tolist()}"
