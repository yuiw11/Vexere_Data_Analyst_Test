# Vexere Data Analyst Test Submission

## 📌 Project Overview
This repository contains the solution for the **Vexere Data Analyst Test**. The project focuses on data cleaning, transformation, and exploratory data analysis (EDA) to derive meaningful insights from the provided dataset.

The workflow is automated using Python scripts to ensure reproducibility and scalability.

## 📂 Project Structure
The project is organized as follows:

```
Vexere_Data_Analyst_Test/
│
├── data/
│   ├── raw/                  # Original dataset (Vexere - Data Analyst - Dataset.xlsx)
│   └── processed/            # Cleaned data ready for analysis (clean_dataset.csv)
│
├── py_scripts/
│   ├── 01_load_and_inspect.py # Initial data inspection (Missing values check)
│   ├── 02_clean_pipeline.py   # Main ETL pipeline (Cleaning & Feature Engineering)
│   └── 03_profile_report.py   # Generates automated HTML profile report
│
├── reports/                  # Generated HTML reports (Vexere_Data_Profile.html)
├── powerbi/                  # Power BI dashboard files
├── slides/                   # Presentation slides
├── README.md                 # Project documentation
└── .venv/                    # Python virtual environment
```

---

## 🚀 How to Run

### 1. Prerequisites
Ensure you have **Python 3.8+** installed. It is recommended to use a virtual environment.

```bash
# Create virtual environment
python -m venv .venv

# Activate environment
# Windows:
.venv\Scripts\activate
# Mac/Linux:
source .venv/bin/activate

# Install dependencies
pip install pandas numpy openpyxl matplotlib missingno ydata-profiling
```

### 2. Execution Steps
Run the scripts in the following order:

#### **Step 1: Data Inspection (Optional)**
Check the initial state of the data and missing values.
```bash
python py_scripts/01_load_and_inspect.py
```

#### **Step 2: Data Cleaning & Transformation (Core)**
Run the main ETL pipeline. This script cleans the raw data and saves the result to `data/processed/clean_dataset.csv`.
```bash
python py_scripts/02_clean_pipeline.py
```
**Key Actions performed:**
*   **imputation**: Handles missing values (Gender: "Unknown", Age: Median, Seat Class: Mode).
*   **datetime parsing**: Standardizes dates and times; creates combined `datetime` columns.
*   **logic validation**: Removes invalid records (e.g., negative lead time, negative duration, age > 120).
*   **feature engineering**: Calculates `gross_revenue`, `net_revenue`, `is_paid`, `is_cancelled`, and `lead_time`.

#### **Step 3: Generate Profile Report**
Generate a comprehensive HTML report for automated EDA.
```bash
python py_scripts/03_profile_report.py
```
*   Output: `reports/Vexere_Data_Profile.html`

---

## 📊 Logic & Assumptions
The data cleaning process (`02_clean_pipeline.py`) follows these strict rules:

1.  **Missing Values**:
    *   `passenger_gender`: Filled with 'Unknown'.
    *   `passenger_age`: Filled with the median age.
    *   `seat_class`: Filled with the mode (most frequent class).
2.  **Invalid Data Removal**:
    *   Rows where `lead_time_days` < 0 (Booking created after departure) are removed.
    *   Rows where `travel_duration_min` <= 0 are removed.
    *   Outlier ages (e.g., negative or > 120) are excluded.
3.  **Revenue Calculation**:
    *   `Gross Revenue` = Ticket Price + Baggage + Insurance.
    *   `Net Revenue` = Gross Revenue - Discount.
    *   Logic Check: If `Discount` > `Ticket Price`, it is capped at the ticket price.

## 📈 Power BI Dashboard
After running Step 2, import `data/processed/clean_dataset.csv` into Power BI located in the `powerbi/` folder to view the dashboard visualizations.

---
**Author**: [Bui Tuyet Minh]
**Date**: January 2026
