import pandas as pd

orders = pd.read_csv("cleaned_data/orders_deduplicated.csv")

delivered = orders[orders["status"] == "DELIVERED"].copy()
refunded = orders[orders["status"] == "REFUNDED"].copy()

# Remove the -R suffix from refund IDs
refunded["original_order_id"] = refunded["order_id"].str.replace(
    "-R", "", regex=False
)

# Match refunds with original delivered orders
matched = refunded.merge(
    delivered,
    left_on="original_order_id",
    right_on="order_id",
    suffixes=("_refund", "_original")
)

print("=" * 55)
print("REFUND ATTRIBUTION VALIDATION")
print("=" * 55)

print("Total refund records:", len(refunded))
print("Matched refund records:", len(matched))
print("Unmatched refund records:", len(refunded) - len(matched))

print("\nRefund records by original order period:")

matched["original_hour"] = pd.to_datetime(
    matched["created_at_ist_original"]
).dt.hour

matched["original_period"] = matched["original_hour"].apply(
    lambda h: "Night" if 0 <= h < 4 else "Day"
)

print(matched["original_period"].value_counts())

print("\nRefund GMV by original order period:")

print(
    matched.groupby("original_period")["gmv_refund"]
    .sum()
    .abs()
)