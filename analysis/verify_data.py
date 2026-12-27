
import pandas as pd
import os

# Main project folder
data_folder = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

# Cleaned data folder
clean_folder = os.path.join(
    data_folder, "cleaned_data"
)

files = [
    "orders_cleaned.csv",
    "customers_cleaned.csv",
    "stores_cleaned.csv",
    "riders_cleaned.csv",
    "experiment_assignment_cleaned.csv",
    "cost_rider_by_hour_cleaned.csv"
]

print("=" * 60)
print("         CLEANED DATASET VERIFICATION")
print("=" * 60)

for file in files:

    path = os.path.join(clean_folder, file)

    df = pd.read_csv(path)

    print("\nDataset:", file)
    print("Rows:", len(df))
    print("Columns:", len(df.columns))
    print("Duplicate rows:", df.duplicated().sum())
    print("Missing values:", df.isnull().sum().sum())

print("\n" + "=" * 60)
print("       VERIFICATION COMPLETED")
print("=" * 60)
