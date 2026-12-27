
import pandas as pd
import os

# Get the main project folder
data_folder = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

# Create a folder for cleaned datasets
clean_folder = os.path.join(data_folder, "cleaned_data")
os.makedirs(clean_folder, exist_ok=True)

print("=" * 60)
print("          ZIPPT0 NIGHT OWL - DATA CLEANING")
print("=" * 60)

# ------------------------------------------------
# STEP 1: CLEAN ORDERS DATASET
# ------------------------------------------------

orders_path = os.path.join(data_folder, "orders.csv")

orders = pd.read_csv(orders_path)

print("\nORIGINAL ORDERS DATASET")
print("-" * 40)
print("Total rows:", len(orders))
print("Total columns:", len(orders.columns))

# Count exact duplicate rows
duplicate_count = orders.duplicated().sum()

print("\nDuplicate rows found:", duplicate_count)

# Remove exact duplicate rows
orders = orders.drop_duplicates()

print("Duplicate rows removed:", duplicate_count)
print("Rows after cleaning:", len(orders))

# Keep missing promo codes and delivery times unchanged
print("\nMissing values after cleaning:")
print(orders.isnull().sum())

# Save cleaned orders dataset
orders_output = os.path.join(
    clean_folder, "orders_cleaned.csv"
)

orders.to_csv(orders_output, index=False)

print("\nSaved: orders_cleaned.csv")


# ------------------------------------------------
# STEP 2: SAVE OTHER DATASETS
# ------------------------------------------------

other_files = [
    "customers.csv",
    "stores.csv",
    "riders.csv",
    "experiment_assignment.csv",
    "cost_rider_by_hour.csv"
]

print("\nSAVING OTHER DATASETS")
print("-" * 40)

for file in other_files:

    file_path = os.path.join(data_folder, file)

    df = pd.read_csv(file_path)

    # Generate cleaned filename
    output_name = file.replace(
        ".csv", "_cleaned.csv"
    )

    output_path = os.path.join(
        clean_folder, output_name
    )

    # Save without changing original values
    df.to_csv(output_path, index=False)

    print(file, "->", output_name)


# ------------------------------------------------
# STEP 3: COMPLETION
# ------------------------------------------------

print("\n" + "=" * 60)
print("          DATA CLEANING COMPLETED")
print("=" * 60)

print("\nCleaned datasets location:")
print(clean_folder)

print("\nOriginal datasets have not been modified.")
