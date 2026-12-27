
import pandas as pd

orders = pd.read_csv("cleaned_data/orders_cleaned.csv")

print("=" * 60)
print("CITY NAME INSPECTION")
print("=" * 60)

print("\nUnique city names:")
print(sorted(orders["city"].dropna().unique()))

print("\nCity-wise order counts:")
print(orders["city"].value_counts(dropna=False))

print("\n" + "=" * 60)
print("REFUND RECORD INSPECTION")
print("=" * 60)

print("\nOrder status counts:")
print(orders["status"].value_counts())

print("\nSample refunded records:")
print(
    orders[orders["status"] == "REFUNDED"]
    .head(10)
    .to_string(index=False)
)

print("\nRefunded records columns:")
print(orders[orders["status"] == "REFUNDED"].columns.tolist())

print("\n" + "=" * 60)
print("INSPECTION COMPLETED")
print("=" * 60)
