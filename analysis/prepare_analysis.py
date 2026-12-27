
import pandas as pd

# Load deduplicated and cleaned orders
orders = pd.read_csv("cleaned_data/orders_deduplicated.csv")

print("=" * 60)
print("PREPARING FINAL ANALYSIS DATA")
print("=" * 60)

print("\nOriginal rows after deduplication:", len(orders))

# Exclude test orders
orders = orders[orders["is_test"] == False].copy()

print("Rows after excluding test orders:", len(orders))

# Filter orders since night delivery launch
orders["created_at_ist"] = pd.to_datetime(orders["created_at_ist"])

launch_date = pd.Timestamp("2026-09-28 00:00:00")

since_launch = orders[
    orders["created_at_ist"] >= launch_date
].copy()

print("\nOrders since launch:", len(since_launch))

# Separate by status
delivered = since_launch[
    since_launch["status"] == "DELIVERED"
].copy()

refunded = since_launch[
    since_launch["status"] == "REFUNDED"
].copy()

cancelled = since_launch[
    since_launch["status"] == "CANCELLED"
].copy()

print("\nDelivered orders:", len(delivered))
print("Refund records:", len(refunded))
print("Cancelled orders:", len(cancelled))

# Save analysis datasets
since_launch.to_csv(
    "cleaned_data/analysis_orders.csv",
    index=False
)

delivered.to_csv(
    "cleaned_data/delivered_orders.csv",
    index=False
)

refunded.to_csv(
    "cleaned_data/refunded_orders.csv",
    index=False
)

cancelled.to_csv(
    "cleaned_data/cancelled_orders.csv",
    index=False
)

print("\n" + "=" * 60)
print("ANALYSIS DATASETS SAVED SUCCESSFULLY")
print("=" * 60)
