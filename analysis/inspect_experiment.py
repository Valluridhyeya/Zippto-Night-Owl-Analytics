import pandas as pd

# Load datasets
orders = pd.read_csv("cleaned_data/analysis_orders.csv")
experiment = pd.read_csv(
    "cleaned_data/experiment_assignment_cleaned.csv"
)

print("=" * 60)
print("EXPERIMENT DATA INSPECTION")
print("=" * 60)

print("\nExperiment groups:")
print(experiment["experiment_group"].value_counts())

print("\nTotal assigned customers:")
print(experiment["customer_id"].nunique())

print("\nAssignment date range:")
print(experiment["assigned_at"].min())
print(experiment["assigned_at"].max())

print("\nOrder status distribution:")
print(orders["status"].value_counts())

print("\nOrder period distribution:")
print(orders["order_period"].value_counts())

print("\nExperiment group names:")
print(experiment["experiment_group"].unique())

print("\nOrder columns:")
print(orders.columns.tolist())