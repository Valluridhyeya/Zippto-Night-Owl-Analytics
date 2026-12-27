import pandas as pd

orders = pd.read_csv("cleaned_data/orders_standardized.csv")

for status in ["DELIVERED", "REFUNDED"]:
    data = orders[orders["status"] == status].copy()

    duplicates = data[data["order_id"].duplicated(keep=False)]

    print("\nSTATUS:", status)
    print("Duplicate rows:", len(duplicates))
    print("Duplicate order IDs:", duplicates["order_id"].nunique())

    for order_id, group in duplicates.groupby("order_id"):
        if len(group) > 1:
            different_columns = [
                col for col in group.columns
                if group[col].nunique(dropna=False) > 1
            ]

            print("\nOrder ID:", order_id)
            print("Different columns:", different_columns)

            if different_columns:
                print(group[["order_id"] + different_columns].to_string(index=False))

            # Limit output to the first 5 duplicate IDs
            if order_id == list(duplicates["order_id"].unique())[4]:
                break