# 02_clean_pipeline.py
import pandas as pd
import numpy as np
from pathlib import Path
from datetime import time
from dateutil import parser

BASE_DIR = Path(__file__).resolve().parents[1]

RAW = BASE_DIR / "data" / "raw" / "Vexere - Data Analyst - Dataset.xlsx"
OUT = BASE_DIR / "data" / "processed" / "clean_dataset.csv"

OUT.parent.mkdir(parents=True, exist_ok=True)


def load() -> pd.DataFrame:
    return pd.read_excel(RAW)


def parse_time_safe(x) -> time:
    if pd.isna(x):
        return time(0, 0)
    if isinstance(x, time):
        return x
    return parser.parse(str(x)).time()


def clean(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    # 2️⃣ missing handling
    df["passenger_gender"] = df["passenger_gender"].fillna("Unknown")
    df["passenger_age"] = df["passenger_age"].fillna(df["passenger_age"].median())

    df["seat_class_missing_flag"] = df["seat_class"].isna().astype(int)
    df["seat_class"] = df["seat_class"].fillna(df["seat_class"].mode()[0])

    # 3️⃣ parse times (FIXED)
    df["departure_time_parsed"] = df["departure_time"].apply(parse_time_safe)
    df["arrival_time_parsed"] = df["arrival_time"].apply(parse_time_safe)

    # 4️⃣ combine date + time
    df["departure_dt"] = pd.to_datetime(
        df["departure_date"].dt.strftime("%Y-%m-%d") + " " + df["departure_time_parsed"].astype(str)
    )
    df["arrival_dt"] = pd.to_datetime(
        df["arrival_date"].dt.strftime("%Y-%m-%d") + " " + df["arrival_time_parsed"].astype(str)
    )

    # 5️⃣ lead time & duration
    df["lead_time_days"] = (df["departure_dt"] - df["created_date"]).dt.days
    df["travel_duration_min"] = (df["arrival_dt"] - df["departure_dt"]).dt.total_seconds() / 60

    # 6️⃣ logic validation
    df = df[
        (df["lead_time_days"] >= 0) &
        (df["travel_duration_min"] > 0)
    ]

    # 7️⃣ outlier handling
    df = df[(df["passenger_age"] >= 0) & (df["passenger_age"] <= 120)]
    df.loc[df["discount_amount"] > df["ticket_price"], "discount_amount"] = df["ticket_price"]

    # 8️⃣ feature engineering
    df["gross_revenue"] = df["ticket_price"] + df["baggage"] + df["insurance_fee"]
    df["net_revenue"] = df["gross_revenue"] - df["discount_amount"]
    df["is_paid"] = (df["ticket_status"] == "Paid").astype(int)
    df["is_cancelled"] = (df["ticket_status"] == "Cancel").astype(int)
    df["booking_month"] = df["created_date"].dt.to_period("M")
    df["departure_month"] = df["departure_dt"].dt.to_period("M")

    # 9️⃣ cast categorical
    cat_cols = [
        "passenger_gender", "ticket_source_name", "ticket_status",
        "from_to_location", "from_to", "airline", "seat_class"
    ]
    for c in cat_cols:
        df[c] = df[c].astype("category")

    # 🔟 drop temp columns
    df = df.drop(columns=[
        "departure_time", "arrival_time",
        "departure_time_parsed", "arrival_time_parsed"
    ])

    return df


def main():
    raw = load()
    clean_df = clean(raw)
    clean_df.to_csv(OUT, index=False)
    print(f"✅ Clean file saved → {OUT}  ({clean_df.shape[0]} rows, {clean_df.shape[1]} cols)")


if __name__ == "__main__":
    main()
