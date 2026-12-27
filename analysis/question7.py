import pandas as pd
import json

# Load datasets
orders = pd.read_csv("cleaned_data/delivered_orders.csv")
stores = pd.read_csv("cleaned_data/stores_standardized.csv")
rider_costs = pd.read_csv("cleaned_data/cost_rider_by_hour_cleaned.csv")

with open("cost_sheet.json", "r") as file:
    costs = json.load(file)

# Merge store information
orders = orders.merge(
    stores[["store_id", "night_enabled"]],
    on="store_id",
    how="left"
)

# Merge rider costs
orders = orders.merge(
    rider_costs,
    left_on="order_hour",
    right_on="hour",
    how="left"
)

# Calculate night order revenue and costs
orders["net_revenue"] = (
    0.22 * (orders["gmv"] - orders["discount"].fillna(0))
    + orders["delivery_fee"]
)

orders["contribution"] = (
    orders["net_revenue"]
    - orders["rider_cost_per_order"]
    - costs["packaging_cost_per_order"]
)

# Keep only night orders
night_orders = orders[
    orders["order_period"] == "Night"
].copy()

# Count night-enabled stores in each city
enabled_stores = (
    stores[stores["night_enabled"] == True]
    .groupby("city")["store_id"]
    .nunique()
)

# Calculate the number of nights since launch
launch_date = pd.Timestamp("2026-09-28")

all_orders = pd.read_csv("cleaned_data/analysis_orders.csv")
last_date = pd.to_datetime(
    all_orders["created_at_ist"]
).max().normalize()

number_of_nights = len(
    pd.date_range(launch_date, last_date, freq="D")
)

# Calculate store cost for each city
city_store_cost = (
    enabled_stores * number_of_nights
    * costs["night_store_cost_per_store_per_night_inr"]
)

# Calculate city-wise contribution margin
result = night_orders.groupby("city").agg(
    total_night_orders=("order_id", "count"),
    contribution_before_store_cost=("contribution", "sum")
)

result["store_cost"] = city_store_cost
result["total_contribution"] = (
    result["contribution_before_store_cost"]
    - result["store_cost"]
)

result["contribution_per_night_order"] = (
    result["total_contribution"]
    / result["total_night_orders"]
)

result = result.sort_values(
    "contribution_per_night_order"
)

print("=" * 60)
print("QUESTION 7: CITY WITH MOST NEGATIVE NIGHT CONTRIBUTION")
print("=" * 60)

print(result.round(2).to_string())

print("\nMost negative city:",
      result["contribution_per_night_order"].idxmin())