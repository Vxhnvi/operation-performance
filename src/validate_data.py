import pandas as pd

# -----------------------------------------
# 1. Load the raw dataset
# -----------------------------------------

df = pd.read_csv("data/raw/orders.csv")

print("Dataset loaded successfully.")
print(f"Total records: {len(df)}")


# -----------------------------------------
# 2. Check for duplicate Order IDs
# -----------------------------------------

duplicate_orders = df["order_id"].duplicated().sum()

print("\nDuplicate Order IDs:", duplicate_orders)


# -----------------------------------------
# 3. Check for missing values
# -----------------------------------------

missing_values = df.isnull().sum()

print("\nMissing values:")
print(missing_values)


# -----------------------------------------
# 4. Check valid statuses
# -----------------------------------------

allowed_statuses = [
    "Completed",
    "Pending",
    "Delayed",
    "Cancelled"
]

invalid_statuses = df[
    ~df["status"].isin(allowed_statuses)
]

print("\nInvalid status records:", len(invalid_statuses))


# -----------------------------------------
# 5. Convert timestamps
# -----------------------------------------

df["start_time"] = pd.to_datetime(
    df["start_time"]
)

df["completion_time"] = pd.to_datetime(
    df["completion_time"]
)


# -----------------------------------------
# 6. Calculate turnaround time
# -----------------------------------------

df["turnaround_hours"] = (
    df["completion_time"] - df["start_time"]
).dt.total_seconds() / 3600

print("\nTurnaround time calculated.")


# -----------------------------------------
# 7. Check negative turnaround time
# -----------------------------------------

negative_tat = df[
    df["turnaround_hours"] < 0
]

print(
    "Negative turnaround records:",
    len(negative_tat)
)


# -----------------------------------------
# 8. Check completed orders
# -----------------------------------------

completed_without_time = df[
    (df["status"] == "Completed")
    & (df["completion_time"].isnull())
]

print(
    "Completed orders without completion time:",
    len(completed_without_time)
)


# -----------------------------------------
# 9. Create a data-quality summary
# -----------------------------------------

print("\n========== DATA QUALITY SUMMARY ==========")

print(
    f"Total records: {len(df)}"
)

print(
    f"Duplicate order IDs: {duplicate_orders}"
)

print(
    f"Records with missing values: "
    f"{df.isnull().any(axis=1).sum()}"
)

print(
    f"Invalid status records: "
    f"{len(invalid_statuses)}"
)

print(
    f"Negative turnaround records: "
    f"{len(negative_tat)}"
)

print(
    f"Completed orders without completion time: "
    f"{len(completed_without_time)}"
)

print("\nValidation completed.")