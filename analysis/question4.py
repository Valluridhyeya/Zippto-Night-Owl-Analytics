import pandas as pd

orders = pd.read_csv("cleaned_data/delivered_orders.csv")

# Calculate AOV for night and day orders
aov = orders.groupby("order_period").agg(
    total_gmv=("gmv", "sum"),
    total_orders=("order_id", "count")
)

aov["AOV"] = aov["total_gmv"] / aov["total_orders"]

print("=" * 55)
print("QUESTION 4: AOV OF NIGHT AND DAY ORDERS")
print("=" * 55)

print(aov.round(2).to_string())