import pandas as pd
import numpy as np

# Make the random data reproducible
np.random.seed(42)

# Number of operational orders
number_of_orders = 1000

# Create order IDs
order_ids = range(10001, 10001 + number_of_orders)

# Possible departments
departments = [
    "Sales",
    "Verification",
    "Fulfilment",
    "Customer Support"
]

# Possible operational categories
categories = [
    "New Order",
    "Document Review",
    "Payment Verification",
    "Customer Query",
    "Order Processing"
]

# Possible priorities
priorities = [
    "Low",
    "Medium",
    "High"
]

# Possible statuses
statuses = [
    "Completed",
    "Pending",
    "Delayed",
    "Cancelled"
]

# Possible exception types
exception_types = [
    "No Exception",
    "Missing Document",
    "Data Error",
    "Payment Issue",
    "System Issue"
]

# Create the dataset
data = {
    "order_id": order_ids,
    "department": np.random.choice(
        departments,
        size=number_of_orders
    ),
    "category": np.random.choice(
        categories,
        size=number_of_orders
    ),
    "priority": np.random.choice(
        priorities,
        size=number_of_orders
    ),
    "status": np.random.choice(
        statuses,
        size=number_of_orders
    ),
    "exception_type": np.random.choice(
        exception_types,
        size=number_of_orders
    )
}

# Convert the dictionary into a DataFrame
df = pd.DataFrame(data)

# Generate start timestamps
df["start_time"] = pd.date_range(
    start="2026-01-01",
    periods=number_of_orders,
    freq="2h"
)

# Generate processing duration in hours
processing_hours = np.random.randint(
    1,
    25,
    size=number_of_orders
)

# Generate completion timestamps
df["completion_time"] = (
    df["start_time"]
    + pd.to_timedelta(processing_hours, unit="h")
)

import os

os.makedirs("data/raw", exist_ok=True)
# Save the dataset
df.to_csv(
    "data/raw/orders.csv",
    index=False
)

print("Dataset created successfully.")
print(f"Number of records: {len(df)}")
print("\nFirst 5 records:")
print(df.head())