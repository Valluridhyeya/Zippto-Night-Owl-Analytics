
import pandas as pd

orders = pd.read_csv("cleaned_data/orders_standardized.csv")

delivered = orders[orders["status"] == "DELIVERED"].copy()
refunded = orders[orders["status"] == "REFUNDED"].copy()

# Find duplicate IDs in delivered orders
duplicate_delivered = delivered[
    delivered["order_id"].duplicated(keep=False)
]

# Find duplicate IDs in refund records
duplicate_refunds = refunded[
    refunded["order_id"].duplicated(keep=False)
]

print("=" * 60)
print("DUPLICATE ORDER ID INVESTIGATION")
print("=" * 60)

print("\nDelivered rows:", len(delivered))
print("Unique delivered order IDs:", delivered["order_id"].nunique())
print("Duplicate delivered rows:", len(duplicate_delivered))

print("\nRefund rows:", len(refunded))
print("Unique refund order IDs:", refunded["order_id"].nunique())
print("Duplicate refund rows:", len(duplicate_refunds))

print("\nSample duplicate delivered IDs:")
print(
    duplicate_delivered[
        ["order_id", "customer_id", "city", "gmv"]
    ].head(15).to_string(index=False)
)

print("\nSample duplicate refund IDs:")
print(
    duplicate_refunds[
        ["order_id", "gmv"]
    ].head(15).to_string(index=False)
)

print("\n" + "=" * 60)
print("INVESTIGATION COMPLETED")
print("=" * 60)
