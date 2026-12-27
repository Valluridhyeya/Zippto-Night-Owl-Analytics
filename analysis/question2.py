import pandas as pd

orders = pd.read_csv("cleaned_data/orders_deduplicated.csv")

delivered = orders[
    (orders["status"] == "DELIVERED") &
    (orders["is_test"] == False)
].copy()

refunded = orders[orders["status"] == "REFUNDED"].copy()

refunded["original_order_id"] = refunded["order_id"].str.replace(
    "-R", "", regex=False
)

# Match refunds to original orders
matched = refunded.merge(
    delivered,
    left_on="original_order_id",
    right_on="order_id",
    suffixes=("_refund", "_original")
)

# Filter using original order date
matched["created_at_ist_original"] = pd.to_datetime(
    matched["created_at_ist_original"]
)

matched = matched[
    matched["created_at_ist_original"] >= "2026-09-28"
]

delivered["created_at_ist"] = pd.to_datetime(
    delivered["created_at_ist"]
)

delivered = delivered[
    delivered["created_at_ist"] >= "2026-09-28"
]

# Calculate GMV and refunds by original city
city_gmv = delivered.groupby("city")["gmv"].sum()

city_refunds = matched.groupby("city_original")[
    "gmv_refund"
].sum().abs()

result = pd.DataFrame({
    "GMV": city_gmv,
    "Refunded_GMV": city_refunds
}).fillna(0)

result["Net_GMV"] = result["GMV"] - result["Refunded_GMV"]

result = result.sort_values("Net_GMV", ascending=False)

print("=" * 55)
print("QUESTION 2: CORRECTED NET GMV BY CITY")
print("=" * 55)
print(result.round(2))

print("\nTotal Net GMV:", round(result["Net_GMV"].sum(), 2))