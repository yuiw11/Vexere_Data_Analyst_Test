# 03_profile_report.py
import os
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"

import pandas as pd
from ydata_profiling import ProfileReport
from pathlib import Path
from pandas.api.types import is_period_dtype

BASE_DIR = Path(__file__).resolve().parents[1]
CLEAN = BASE_DIR / "data" / "processed" / "clean_dataset.csv"
OUT = BASE_DIR / "reports" / "Vexere_Data_Profile.html"

OUT.parent.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(
    CLEAN,
    parse_dates=[
        "created_date",
        "departure_date",
        "arrival_date",
        "departure_dt",
        "arrival_dt",
    ]
)

# 🔧 FIX Period dtype (booking_month, departure_month)
for col in df.columns:
    if is_period_dtype(df[col]):
        df[col] = df[col].astype(str)

profile = ProfileReport(
    df,
    title="VEXERE – Business Overview – Data Profile",
    explorative=True,
    correlations={"pearson": {"calculate": True}},
    missing_diagrams={
        "matrix": True,
        "bar": True,
        "heatmap": False,
    },
    interactions=None,
)

profile.to_file(OUT)
print(f"🔍 Profile saved → {OUT}")
