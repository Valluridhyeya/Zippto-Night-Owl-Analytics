
import pandas as pd
import os

# Locate project folder
data_folder = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

clean_folder = os.path.join(
    data_folder, "cleaned_data"
)

input_path = os.path.join(
    clean_folder, "orders_cleaned.csv"
)

output_path = os.path.join(
    clean_folder, "orders_timestamp_processed.csv"
)

# Load cleaned orders
orders = pd.read_csv(input_path)

print("=" * 60)
print("          TIMESTAMP CONVERSION TO IST")
print("=" * 60)

# Create an empty datetime column
orders["created_at_ist"] = pd.Series(
    pd.NaT,
    index=orders.index,
    dtype="datetime64[ns]"
)

# Separate legacy POS and app records
legacy_mask = orders["source_system"] == "legacy_pos"
app_mask = orders["source_system"] == "app"

# Convert legacy POS timestamps from UTC to IST
legacy_utc = pd.to_datetime(
    orders.loc[legacy_mask, "created_at"],
    utc=True,
    errors="coerce"
)

orders.loc[legacy_mask, "created_at_ist"] = (
    legacy_utc.dt.tz_convert("Asia/Kolkata")
    .dt.tz_localize(None)
)

# App timestamps are already in IST
orders.loc[app_mask, "created_at_ist"] = pd.to_datetime(
    orders.loc[app_mask, "created_at"],
    errors="coerce"
)

# Extract date and hour in IST
orders["order_date"] = orders["created_at_ist"].dt.date

orders["order_hour"] = orders["created_at_ist"].dt.hour

# Classify Night and Day
orders["order_period"] = orders["order_hour"].apply(
    lambda hour: "Night" if 0 <= hour < 4 else "Day"
)

# Identify orders since launch
launch_date = pd.Timestamp("2026-09-28 00:00:00")

orders["since_launch"] = (
    orders["created_at_ist"] >= launch_date
)

# Display results
print("\nSource-wise timestamp conversion:")

print(
    orders.groupby("source_system")[
        "created_at_ist"
    ].agg(["count", "min", "max"])
)

print("\nNight and Day order distribution:")
print(orders["order_period"].value_counts())

print("\nOrders since launch:")
print(orders["since_launch"].value_counts())

print(
    "\nMissing converted timestamps:",
    orders["created_at_ist"].isnull().sum()
)

# Save processed dataset
orders.to_csv(output_path, index=False)

print("\nProcessed dataset saved:")
print(output_path)

print("\n" + "=" * 60)
print("       TIMESTAMP PROCESSING COMPLETED")
print("=" * 60)
