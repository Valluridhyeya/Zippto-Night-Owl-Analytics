import pandas as pd

orders = pd.read_csv("cleaned_data/delivered_orders.csv")
experiment = pd.read_csv(
    "cleaned_data/experiment_assignment_cleaned.csv"
)

# Keep only night orders
night_orders = orders[orders["order_period"] == "Night"]

# Count night orders for each customer
customer_orders = (
    night_orders.groupby("customer_id")
    .size()
    .reset_index(name="night_orders")
)

# Include customers who placed zero night orders
data = experiment.merge(
    customer_orders,
    on="customer_id",
    how="left"
)

data["night_orders"] = data["night_orders"].fillna(0)

# Calculate experiment metrics
data["converted"] = data["night_orders"] > 0

results = data.groupby("experiment_group").agg(
    assigned_users=("customer_id", "nunique"),
    converted_users=("converted", "sum"),
    total_night_orders=("night_orders", "sum"),
    avg_orders_per_user=("night_orders", "mean")
)

results["conversion_rate"] = (
    results["converted_users"] / results["assigned_users"] * 100
)

print("=" * 65)
print("EXPERIMENT: NIGHT ORDER CONVERSION AND FREQUENCY")
print("=" * 65)
print(results.round(4).to_string())

print("\nCONVERSION LIFT")
control_rate = results.loc["control", "conversion_rate"]
free_rate = results.loc["free_delivery", "conversion_rate"]

lift = ((free_rate - control_rate) / control_rate) * 100

print("Conversion lift:", round(lift, 2), "%")
import math

# Extract values
n1 = results.loc["control", "assigned_users"]
n2 = results.loc["free_delivery", "assigned_users"]

x1 = results.loc["control", "converted_users"]
x2 = results.loc["free_delivery", "converted_users"]

p1 = x1 / n1
p2 = x2 / n2

# Pooled conversion rate
pooled = (x1 + x2) / (n1 + n2)

# Standard error for z-test
se_test = math.sqrt(
    pooled * (1 - pooled) * (1/n1 + 1/n2)
)

z_score = (p2 - p1) / se_test

# Two-sided p-value
p_value = 1 - math.erf(abs(z_score) / math.sqrt(2))

# 95% confidence interval for difference
se_ci = math.sqrt(
    p1 * (1-p1)/n1 + p2 * (1-p2)/n2
)

lower = (p2 - p1) - 1.96 * se_ci
upper = (p2 - p1) + 1.96 * se_ci

print("\nSTATISTICAL SIGNIFICANCE TEST")
print("Z-score:", round(z_score, 4))
print("P-value:", round(p_value, 6))
print(
    "95% CI for conversion difference:",
    round(lower * 100, 4),
    "to",
    round(upper * 100, 4),
    "percentage points"
)