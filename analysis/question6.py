import pandas as pd
import json

# Load datasets
orders = pd.read_csv("cleaned_data/delivered_orders.csv")
stores = pd.read_csv("cleaned_data/stores_standardized.csv")
rider_costs = pd.read_csv("cleaned_data/cost_rider_by_hour_cleaned.csv")

with open("cost_sheet.json", "r") as file:
    costs = json.load(file)

# Merge store and rider cost information
orders = orders.merge(
    stores[["store_id", "night_enabled"]],
    on="store_id",
    how="left"
)

orders = orders.merge(
    rider_costs,
    left_on="order_hour",
    right_on="hour",
    how="left"
)

# Calculate net revenue
orders["net_revenue"] = (
    0.22 * (orders["gmv"] - orders["discount"].fillna(0))
    + orders["delivery_fee"]
)

# Calculate order-level variable costs
orders["packaging_cost"] = costs["packaging_cost_per_order"]

orders["contribution_before_store_cost"] = (
    orders["net_revenue"]
    - orders["rider_cost_per_order"]
    - orders["packaging_cost"]
)

# Calculate night store cost for every night-enabled store-night
night_orders = orders[orders["order_period"] == "Night"].copy()

launch_date = pd.Timestamp("2026-09-28")
all_orders = pd.read_csv("cleaned_data/analysis_orders.csv")

last_date = pd.to_datetime(
    all_orders["created_at_ist"]
).max().normalize()
all_dates = pd.date_range(launch_date, last_date, freq="D")

enabled_stores = stores[stores["night_enabled"] == True]

total_store_night_cost = (
    len(enabled_stores)
    * len(all_dates)
    * costs["night_store_cost_per_store_per_night_inr"]
)

# Calculate contribution margin
day_orders = orders[orders["order_period"] == "Day"].copy()

day_cm = (
    day_orders["contribution_before_store_cost"].sum()
    / len(day_orders)
)

night_cm = (
    night_orders["contribution_before_store_cost"].sum()
    - total_store_night_cost
) / len(night_orders)

print("=" * 60)
print("QUESTION 6: CONTRIBUTION MARGIN PER ORDER")
print("=" * 60)

print("Delivered orders:", len(orders))
print("Day orders:", len(day_orders))
print("Night orders:", len(night_orders))
print("Night-enabled stores:", len(enabled_stores))
print("Number of nights:", len(all_dates))
print("Total night store cost: Rs.", round(total_store_night_cost, 2))

print("\nContribution margin per order:")
print("Day: Rs.", round(day_cm, 2))
print("Night: Rs.", round(night_cm, 2))