
import pandas as pd
import os

# Locate project folder
data_folder = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

# Load cleaned orders
file_path = os.path.join(
    data_folder,
    "cleaned_data",
    "orders_cleaned.csv"
)

orders = pd.read_csv(file_path)

print("=" * 60)
print("          TIMESTAMP INSPECTION")
print("=" * 60)

# Display timestamp examples
print("\nFirst 10 created_at values:")
print(orders["created_at"].head(10).to_string(index=False))

# Check source systems
print("\nSource system distribution:")
print(orders["source_system"].value_counts())

# Check status distribution
print("\nOrder status distribution:")
print(orders["status"].value_counts())

# Check test orders
print("\nTest order distribution:")
print(orders["is_test"].value_counts())

print("\n" + "=" * 60)
print("       TIMESTAMP INSPECTION COMPLETED")
print("=" * 60)
