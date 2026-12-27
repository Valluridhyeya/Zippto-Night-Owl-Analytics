import pandas as pd

orders = pd.read_csv("cleaned_data/delivered_orders.csv")
experiment = pd.read_csv(
    "cleaned_data/experiment_assignment_cleaned.csv"
)

# Keep night orders
night = orders[orders["order_period"] == "Night"].copy()

# Convert timestamp to datetime
night["created_at_ist"] = pd.to_datetime(night["created_at_ist"])

# Find the week beginning date
night["week"] = (
    night["created_at_ist"]
    .dt.to_period("W-SUN")
    .dt.start_time
)

# Attach experiment group
night = night.merge(
    experiment[["customer_id", "experiment_group"]],
    on="customer_id",
    how="inner"
)

# Count night orders per week and group
weekly = night.groupby(
    ["week", "experiment_group"]
).agg(
    night_orders=("order_id", "count"),
    active_customers=("customer_id", "nunique")
).reset_index()

# Add assigned customer count for each group
group_sizes = experiment.groupby("experiment_group")[
    "customer_id"
].nunique()

weekly["assigned_users"] = weekly["experiment_group"].map(group_sizes)

weekly["orders_per_assigned_user"] = (
    weekly["night_orders"] / weekly["assigned_users"]
)

print("=" * 75)
print("WEEKLY NIGHT ORDER TREND BY EXPERIMENT GROUP")
print("=" * 75)

print(
    weekly.pivot(
        index="week",
        columns="experiment_group",
        values="orders_per_assigned_user"
    ).round(4).to_string()
)

print("\nWEEKLY TOTAL NIGHT ORDERS")
print(
    weekly.pivot(
        index="week",
        columns="experiment_group",
        values="night_orders"
    ).fillna(0).to_string()
)