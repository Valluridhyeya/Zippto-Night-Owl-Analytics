import pandas as pd
import math

orders = pd.read_csv("cleaned_data/delivered_orders.csv")
experiment = pd.read_csv(
    "cleaned_data/experiment_assignment_cleaned.csv"
)
rider_cost = pd.read_csv("cost_rider_by_hour.csv")

# Keep night orders
night = orders[orders["order_period"] == "Night"].copy()

# Attach experiment group
night = night.merge(
    experiment[["customer_id", "experiment_group"]],
    on="customer_id",
    how="inner"
)

# Attach hourly rider cost
night = night.merge(
    rider_cost,
    left_on="order_hour",
    right_on="hour",
    how="left"
)

night["discount"] = night["discount"].fillna(0)

# Calculate contribution before fixed store costs
night["variable_margin"] = (
    0.22 * (night["gmv"] - night["discount"])
    + night["delivery_fee"]
    - night["rider_cost_per_order"]
    - 7
)

# Allocate fixed night store costs across all night orders
total_store_cost = 16 * 57 * 2300
store_cost_per_order = total_store_cost / len(night)

night["fully_loaded_margin"] = (
    night["variable_margin"] - store_cost_per_order
)

# Aggregate orders and margin for each customer
customer_results = night.groupby("customer_id").agg(
    night_orders=("order_id", "count"),
    total_gmv=("gmv", "sum"),
    variable_margin=("variable_margin", "sum"),
    fully_loaded_margin=("fully_loaded_margin", "sum")
).reset_index()

# Include every assigned customer, including zero-order customers
data = experiment.merge(
    customer_results,
    on="customer_id",
    how="left"
)

for column in [
    "night_orders",
    "total_gmv",
    "variable_margin",
    "fully_loaded_margin"
]:
    data[column] = data[column].fillna(0)

# Compare average contribution per assigned customer
def compare(control, free):
    difference = free.mean() - control.mean()

    se = math.sqrt(
        control.var() / len(control)
        + free.var() / len(free)
    )

    z = difference / se
    p = math.erfc(abs(z) / math.sqrt(2))

    lower = difference - 1.96 * se
    upper = difference + 1.96 * se

    return difference, p, lower, upper

for metric in ["variable_margin", "fully_loaded_margin"]:

    control = data[
        data["experiment_group"] == "control"
    ][metric]

    free = data[
        data["experiment_group"] == "free_delivery"
    ][metric]

    difference, p, lower, upper = compare(control, free)

    print("\n" + metric.upper())
    print("Control per assigned customer:", round(control.mean(), 2))
    print("Free delivery per assigned customer:", round(free.mean(), 2))
    print("Difference:", round(difference, 2))
    print("Approximate p-value:", f"{p:.8f}")
    print("95% CI:", round(lower, 2), "to", round(upper, 2))

print("\nAssigned customers:", len(data))
print("Night orders:", len(night))
print("Total night store cost:", total_store_cost)
print("Store cost per night order:", round(store_cost_per_order, 2))