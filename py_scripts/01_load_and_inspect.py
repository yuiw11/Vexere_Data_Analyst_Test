import os
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"

import pandas as pd
import missingno as msno
import matplotlib.pyplot as plt
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
RAW_PATH = BASE_DIR / "data" / "raw" / "Vexere - Data Analyst - Dataset.xlsx"

df = pd.read_excel(RAW_PATH)

missing_summary = (
    df.isnull()
      .sum()
      .to_frame("missing_count")
      .assign( missing_pct=lambda x: x["missing_count"] / len(df) * 100 )
      .query("missing_count > 0")
      .sort_values("missing_count", ascending=False)
)

missing_summary

