import pandas as pd

# Load delivered orders since launch
orders = pd.read_csv("cleaned_data/delivered_orders.csv")

# Count total delivered orders
total_orders = len(orders)

# Count night orders (00:00 to 03:59 IST)
night_orders = len(orders[orders["order_period"] == "Night"])

# Calculate night order percentage
night_percentage = (night_orders / total_orders) * 100

print("=" * 55)
print("QUESTION 3: NIGHT ORDER SHARE SINCE LAUNCH")
print("=" * 55)

print("Total delivered orders:", total_orders)
print("Night orders:", night_orders)
print("Night order share:", round(night_percentage, 2), "%")