import pandas as pd

customers = pd.read_csv("cleaned_data/customers_standardized.csv")
experiment = pd.read_csv("cleaned_data/experiment_assignment_cleaned.csv")

data = experiment.merge(
    customers[["customer_id", "city"]],
    on="customer_id",
    how="left"
)

print("CUSTOMER DISTRIBUTION BY CITY AND GROUP")
print("=" * 60)

print(pd.crosstab(data["city"], data["experiment_group"]))

print("\nCITY PERCENTAGE WITHIN EACH GROUP")
print("=" * 60)

print(
    pd.crosstab(
        data["city"],
        data["experiment_group"],
        normalize="columns"
    ).round(4) * 100
)