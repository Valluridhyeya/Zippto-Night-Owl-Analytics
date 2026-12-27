import pandas as pd

# Load delivered orders since launch
orders = pd.read_csv("cleaned_data/delivered_orders.csv")

# Keep only night orders
night_orders = orders[
    orders["order_period"] == "Night"
]

# Count night orders per customer
customer_orders = night_orders.groupby(
    "customer_id"
).size()

# Customers with at least one night order
total_customers = len(customer_orders)

# Customers with two or more night orders
repeat_customers = (customer_orders >= 2).sum()

# Calculate repeat rate
repeat_rate = (
    repeat_customers / total_customers
) * 100

print("=" * 55)
print("QUESTION 8: NIGHT REPEAT RATE")
print("=" * 55)

print("Customers with night orders:", total_customers)
print("Repeat night customers:", repeat_customers)
print("Night repeat rate:", round(repeat_rate, 2), "%")