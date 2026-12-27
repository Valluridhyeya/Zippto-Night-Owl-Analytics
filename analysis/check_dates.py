import pandas as pd

files = [
    "cleaned_data/analysis_orders.csv",
    "cleaned_data/delivered_orders.csv",
    "cleaned_data/orders_timestamp_processed.csv"
]

for file in files:
    df = pd.read_csv(file)

    df["created_at_ist"] = pd.to_datetime(
        df["created_at_ist"]
    )

    print("\n" + "=" * 50)
    print("FILE:", file)
    print("Minimum date:", df["created_at_ist"].min())
    print("Maximum date:", df["created_at_ist"].max())