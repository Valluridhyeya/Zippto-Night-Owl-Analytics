import pandas as pd

# Load standardized data
orders = pd.read_csv("cleaned_data/orders_standardized.csv")

print("Rows before deduplication:", len(orders))

# Prefer app records when the same order exists in both systems
orders["source_priority"] = orders["source_system"].map({
    "app": 1,
    "legacy_pos": 2
})

orders = orders.sort_values("source_priority")

# Keep one record per order ID and status
orders_deduplicated = orders.drop_duplicates(
    subset=["order_id", "status"],
    keep="first"
).copy()

orders_deduplicated = orders_deduplicated.drop(
    columns=["source_priority"]
)

print("Rows after deduplication:", len(orders_deduplicated))
print("Duplicate rows removed:", len(orders) - len(orders_deduplicated))

print("\nRemaining duplicate order IDs:")
print(
    orders_deduplicated[
        orders_deduplicated.duplicated(
            subset=["order_id", "status"],
            keep=False
        )
    ].shape[0]
)

# Save output
orders_deduplicated.to_csv(
    "cleaned_data/orders_deduplicated.csv",
    index=False
)

print("\nDeduplicated file saved successfully.")