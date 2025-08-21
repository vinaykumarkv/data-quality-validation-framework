# 🛡️ Data Quality Validation Framework

A **portfolio project** that demonstrates how to build a **Data Quality Validation Framework** for data pipelines using **Python + Pytest**.  
The framework ensures clean and reliable data before loading into BI dashboards or analytics systems.

---

## 📌 Project Overview
Modern analytics relies on trustworthy data. This project implements **automated validation checks** to catch data issues at the source:
- ✅ Schema validation  
- ✅ Null handling  
- ✅ Referential integrity  
- ✅ Threshold-based error detection  

With this framework, bad data is stopped **before it reaches dashboards**.

---

## 🏗️ Architecture (Star Schema)
The data model follows a **Star Schema**:

- **Fact Table**: `fact_sales.csv`  
- **Dimension Tables**: `dim_patients.csv`, `dim_doctors.csv`, `dim_drugs.csv`, etc.  

![Schema Diagram](docs/star_schema.png)

---

## 📂 Project Structure

data-quality-validation-framework/  
│── data/                     # Sample datasets  
│   ├── fact_sales.csv  
│   ├── dim_patients.csv  
│   ├── dim_doctors.csv  
│  
│── tests/                    # Pytest validation tests  
│   ├── test_schema.py  
│   ├── test_nulls.py  
│   ├── test_referential.py  
│  
│── src/                      # Helper functions  
│   ├── __init__.py  
│   ├── data_loader.py  
│  
│── requirements.txt          # Dependencies  
│── pytest.ini                # Pytest config  
│── README.md                 # Documentation  

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the repository
git clone https://github.com/your-username/data-quality-validation-framework.git  
cd data-quality-validation-framework  

### 2️⃣ Create a virtual environment
python -m venv .venv  
source .venv/bin/activate   # On Windows: .venv\Scripts\activate  

### 3️⃣ Install dependencies
pip install -r requirements.txt  

### 4️⃣ Run validations
pytest -v  

---

## 🧪 Example Test Results

When invalid data exists in the dataset (e.g., `patient_id = 999` in `fact_sales.csv`):

FAILED tests/test_referential.py::test_patient_id_referential_integrity - AssertionError: Invalid patient_id found: [999]  

This shows that the framework **successfully caught bad data** before it reached the analytics layer.

---

## 🚀 Enhancements
Future improvements could include:  
- Adding **CI/CD pipeline** (GitHub Actions) to run validations on every commit.  
- Extending tests with **business rules** (e.g., sales amount > 0).  
- Writing results to a **logging system** or sending alerts via Slack/Email.  
- Supporting multiple data sources (databases, APIs, streaming).  

---

## 📊 Impact
By integrating this framework into a data pipeline:  
- 🔒 Ensures **data integrity**  
- 📉 Reduces risk of **bad dashboards**  
- ⚡ Automates **data quality monitoring**  

This project demonstrates practical **Data Engineering + Software Engineering** skills and is portfolio-ready.
