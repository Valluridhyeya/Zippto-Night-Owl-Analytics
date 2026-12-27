import pandas as pd

orders = pd.read_csv("cleaned_data/delivered_orders.csv")

# Check whether each order was delivered on time
orders["on_time"] = (
    orders["delivered_minutes"] <= orders["promised_minutes"]
)

# Calculate on-time percentage for night and day
result = orders.groupby("order_period").agg(
    total_orders=("order_id", "count"),
    on_time_orders=("on_time", "sum")
)

result["on_time_percentage"] = (
    result["on_time_orders"] / result["total_orders"]
) * 100

print("=" * 55)
print("QUESTION 5: ON-TIME DELIVERY PERCENTAGE")
print("=" * 55)

print(result.round(2).to_string())