import pandas as pd
import os

# -----------------------------------------
# 1. Load validated/raw data
# -----------------------------------------

df = pd.read_csv("data/raw/orders.csv")

print("Raw dataset loaded.")
print(f"Records loaded: {len(df)}")


# -----------------------------------------
# 2. Convert timestamps
# -----------------------------------------

df["start_time"] = pd.to_datetime(
    df["start_time"]
)

df["completion_time"] = pd.to_datetime(
    df["completion_time"]
)


# -----------------------------------------
# 3. Calculate Turnaround Time
# -----------------------------------------

df["turnaround_hours"] = (
    df["completion_time"] - df["start_time"]
).dt.total_seconds() / 3600


# -----------------------------------------
# 4. Create Exception Flag
# -----------------------------------------

df["is_exception"] = (
    df["exception_type"] != "No Exception"
)


# -----------------------------------------
# 5. Create TAT Category
# -----------------------------------------

def categorize_tat(hours):

    if pd.isna(hours):
        return "Not Completed"

    elif hours <= 4:
        return "Fast"

    elif hours <= 8:
        return "Normal"

    elif hours <= 16:
        return "Slow"

    else:
        return "Very Slow"


df["tat_category"] = (
    df["turnaround_hours"]
    .apply(categorize_tat)
)


# -----------------------------------------
# 6. Create processed-data folder
# -----------------------------------------

os.makedirs(
    "data/processed",
    exist_ok=True
)


# -----------------------------------------
# 7. Save processed dataset
# -----------------------------------------

df.to_csv(
    "data/processed/cleaned_orders.csv",
    index=False
)


# -----------------------------------------
# 8. Display results
# -----------------------------------------

print("\nTransformation completed.")

print(
    f"Processed records: {len(df)}"
)

print("\nNew analytical columns:")

print(
    df[
        [
            "turnaround_hours",
            "is_exception",
            "tat_category"
        ]
    ].head()
)

print(
    "\nProcessed dataset saved to:"
)

print(
    "data/processed/cleaned_orders.csv"
)