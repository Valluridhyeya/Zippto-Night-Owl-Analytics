
import pandas as pd

# Load the deduplicated dataset
orders = pd.read_csv("cleaned_data/orders_deduplicated.csv")

# Exclude test orders
orders = orders[orders["is_test"] == False]

# Keep delivered orders only
delivered = orders[orders["status"] == "DELIVERED"]

print("=" * 50)
print("QUESTION 1: TOTAL DELIVERED ORDERS")
print("=" * 50)

print("Total delivered orders after cleaning:", len(delivered))
print("Unique order IDs:", delivered["order_id"].nunique())
