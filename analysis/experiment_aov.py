import pandas as pd

orders = pd.read_csv("cleaned_data/delivered_orders.csv")
experiment = pd.read_csv(
    "cleaned_data/experiment_assignment_cleaned.csv"
)

# Keep night orders only
night = orders[orders["order_period"] == "Night"].copy()

# Attach experiment group
night = night.merge(
    experiment[["customer_id", "experiment_group"]],
    on="customer_id",
    how="inner"
)

# Calculate metrics by experiment group
results = night.groupby("experiment_group").agg(
    night_orders=("order_id", "count"),
    total_gmv=("gmv", "sum"),
    total_discount=("discount", "sum"),
    total_delivery_fee=("delivery_fee", "sum"),
    average_gmv=("gmv", "mean"),
    average_discount=("discount", "mean"),
    average_delivery_fee=("delivery_fee", "mean")
)

print("=" * 65)
print("NIGHT ORDER VALUE BY EXPERIMENT GROUP")
print("=" * 65)
print(results.round(2).to_string())