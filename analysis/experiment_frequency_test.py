import pandas as pd
import math

orders = pd.read_csv("cleaned_data/delivered_orders.csv")
experiment = pd.read_csv(
    "cleaned_data/experiment_assignment_cleaned.csv"
)

# Keep night orders
night = orders[orders["order_period"] == "Night"]

# Count orders for every customer
counts = night.groupby("customer_id").size()

# Include customers with zero night orders
data = experiment[["customer_id", "experiment_group"]].copy()
data["night_orders"] = data["customer_id"].map(counts).fillna(0)

control = data[data["experiment_group"] == "control"]["night_orders"]
free = data[data["experiment_group"] == "free_delivery"]["night_orders"]

# Calculate average and variance
mean_control = control.mean()
mean_free = free.mean()

var_control = control.var()
var_free = free.var()

n_control = len(control)
n_free = len(free)

# Welch standard error
se = math.sqrt(
    var_control / n_control + var_free / n_free
)

difference = mean_free - mean_control
z_score = difference / se

# Approximate two-sided p-value
p_value = 1 - math.erf(abs(z_score) / math.sqrt(2))

# 95% confidence interval
lower = difference - 1.96 * se
upper = difference + 1.96 * se

print("=" * 65)
print("NIGHT ORDER FREQUENCY SIGNIFICANCE TEST")
print("=" * 65)

print("Control average:", round(mean_control, 4))
print("Free delivery average:", round(mean_free, 4))
print("Difference:", round(difference, 4))
print("Relative lift:", round(difference / mean_control * 100, 2), "%")
print("Z-score:", round(z_score, 4))
print("Approximate p-value:", round(p_value, 6))
print(
    "95% confidence interval:",
    round(lower, 4),
    "to",
    round(upper, 4)
)