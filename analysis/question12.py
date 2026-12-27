import pandas as pd

# Load datasets
orders = pd.read_csv("cleaned_data/delivered_orders.csv")
experiment = pd.read_csv(
    "cleaned_data/experiment_assignment_cleaned.csv"
)

# Keep only night orders
night_orders = orders[
    orders["order_period"] == "Night"
]

# Count night orders per customer
customer_orders = night_orders.groupby(
    "customer_id"
).size()

# Merge experiment assignments with night order counts
data = experiment.merge(
    customer_orders.rename("night_orders"),
    on="customer_id",
    how="left"
)

# Customers without night orders get zero
data["night_orders"] = data["night_orders"].fillna(0)

# Calculate group-level results
result = data.groupby("experiment_group").agg(
    assigned_users=("customer_id", "nunique"),
    total_night_orders=("night_orders", "sum")
)

result["night_orders_per_user"] = (
    result["total_night_orders"] / result["assigned_users"]
)

print("=" * 60)
print("QUESTION 12: EXPERIMENT ANALYSIS")
print("=" * 60)

print(result.round(4).to_string())

# Calculate percentage lift
free_delivery = result.loc[
    "free_delivery", "night_orders_per_user"
]

control = result.loc[
    "control", "night_orders_per_user"
]

lift = ((free_delivery - control) / control) * 100

print("\nPercentage lift:", round(lift, 2), "%")