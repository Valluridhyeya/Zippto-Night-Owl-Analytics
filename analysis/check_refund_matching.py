
import pandas as pd

orders = pd.read_csv("cleaned_data/orders_standardized.csv")

delivered = orders[orders["status"] == "DELIVERED"].copy()
refunded = orders[orders["status"] == "REFUNDED"].copy()

# Remove -R suffix from refund IDs
refunded["original_order_id"] = (
    refunded["order_id"].astype(str).str.replace(r"-R$", "", regex=True)
)

# Match refund IDs with delivered order IDs
matched = refunded.merge(
    delivered[["order_id", "customer_id", "city", "gmv"]],
    left_on="original_order_id",
    right_on="order_id",
    how="left",
    suffixes=("_refund", "_original")
)

print("=" * 60)
print("REFUND MATCHING ANALYSIS")
print("=" * 60)

total = len(refunded)
matched_count = matched["order_id_original"].notna().sum()
unmatched_count = total - matched_count

print("\nTotal refund records:", total)
print("Matched refund records:", matched_count)
print("Unmatched refund records:", unmatched_count)

print("\nRefund GMV total:", refunded["gmv"].sum())

print("\nSample matched records:")
print(
    matched[
        ["order_id_refund", "original_order_id",
         "gmv_refund", "gmv_original"]
    ].head(10).to_string(index=False)
)

print("\n" + "=" * 60)
print("REFUND MATCHING COMPLETED")
print("=" * 60)
