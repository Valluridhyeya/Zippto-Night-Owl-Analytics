import pandas as pd

orders = pd.read_csv("cleaned_data/orders_deduplicated.csv")

delivered = orders[orders["status"] == "DELIVERED"].copy()
refunded = orders[orders["status"] == "REFUNDED"].copy()

refunded["original_order_id"] = refunded["order_id"].str.replace(
    "-R", "", regex=False
)

matched = refunded.merge(
    delivered,
    left_on="original_order_id",
    right_on="order_id",
    suffixes=("_refund", "_original")
)

# Keep original orders since launch and exclude test orders
matched["created_at_ist_original"] = pd.to_datetime(
    matched["created_at_ist_original"]
)

matched = matched[
    (matched["created_at_ist_original"] >= "2026-09-28")
    & (matched["is_test_original"] == False)
]

matched["hour"] = matched["created_at_ist_original"].dt.hour

matched["period"] = matched["hour"].apply(
    lambda h: "Night" if 0 <= h < 4 else "Day"
)

# Use original order GMV as denominator
delivered_since = delivered[
    (pd.to_datetime(delivered["created_at_ist"]) >= "2026-09-28")
    & (delivered["is_test"] == False)
].copy()

delivered_since["hour"] = pd.to_datetime(
    delivered_since["created_at_ist"]
).dt.hour

delivered_since["period"] = delivered_since["hour"].apply(
    lambda h: "Night" if 0 <= h < 4 else "Day"
)

gmv = delivered_since.groupby("period")["gmv"].sum()
refunds = matched.groupby("period")["gmv_refund"].sum().abs()

result = pd.DataFrame({
    "GMV": gmv,
    "Refunded_GMV": refunds
}).fillna(0)

result["Refund_Rate_Percent"] = (
    result["Refunded_GMV"] / result["GMV"] * 100
)

print("=" * 55)
print("QUESTION 9: CORRECTED REFUND RATE")
print("=" * 55)
print(result.round(2))