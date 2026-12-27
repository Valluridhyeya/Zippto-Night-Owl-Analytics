import pandas as pd

orders = pd.read_csv("cleaned_data/delivered_orders.csv")
experiment = pd.read_csv(
    "cleaned_data/experiment_assignment_cleaned.csv"
)
rider_cost = pd.read_csv("cost_rider_by_hour.csv")

# Keep night orders only
night = orders[orders["order_period"] == "Night"].copy()

# Attach experiment group
night = night.merge(
    experiment[["customer_id", "experiment_group"]],
    on="customer_id",
    how="inner"
)

# Attach rider cost based on order hour
night = night.merge(
    rider_cost,
    left_on="order_hour",
    right_on="hour",
    how="left"
)

# Calculate revenue and variable costs
night["discount"] = night["discount"].fillna(0)

night["net_revenue"] = (
    0.22 * (night["gmv"] - night["discount"])
    + night["delivery_fee"]
)

night["variable_cost"] = (
    night["rider_cost_per_order"] + 7
)

night["margin_before_store"] = (
    night["net_revenue"] - night["variable_cost"]
)

# Night store cost: 16 stores x 57 nights x Rs. 2,300
total_store_cost = 16 * 57 * 2300

# Allocate store cost across all night orders
total_night_orders = len(night)
store_cost_per_order = total_store_cost / total_night_orders

# Calculate results by experiment group
results = night.groupby("experiment_group").agg(
    night_orders=("order_id", "count"),
    total_gmv=("gmv", "sum"),
    margin_before_store=("margin_before_store", "sum")
)

results["allocated_store_cost"] = (
    results["night_orders"] * store_cost_per_order
)

results["total_contribution"] = (
    results["margin_before_store"]
    - results["allocated_store_cost"]
)

results["contribution_per_order"] = (
    results["total_contribution"] / results["night_orders"]
)

print("=" * 70)
print("NIGHT CONTRIBUTION MARGIN BY EXPERIMENT GROUP")
print("=" * 70)

print(results.round(2).to_string())

print("\nTotal night store cost:", total_store_cost)
print("Store cost per night order:", round(store_cost_per_order, 2))