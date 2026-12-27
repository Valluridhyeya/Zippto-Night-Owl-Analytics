import pandas as pd

orders = pd.read_csv("cleaned_data/orders_standardized.csv")

# These columns naturally differ between the two source systems
ignore_columns = [
    "created_at",
    "source_system",
    "created_at_ist",
    "order_date",
    "order_hour",
    "order_period",
    "since_launch"
]

for status in ["DELIVERED", "REFUNDED"]:
    data = orders[orders["status"] == status].copy()

    duplicate_groups = data[
        data["order_id"].duplicated(keep=False)
    ]

    conflicts = []

    for order_id, group in duplicate_groups.groupby("order_id"):
        check_columns = [
            col for col in data.columns
            if col not in ignore_columns and col != "order_id"
        ]

        different = [
            col for col in check_columns
            if group[col].nunique(dropna=False) > 1
        ]

        if different:
            conflicts.append((order_id, different))

    print("\nSTATUS:", status)
    print("Total rows:", len(data))
    print("Unique order IDs:", data["order_id"].nunique())
    print("Duplicate order IDs:", duplicate_groups["order_id"].nunique())
    print("Extra duplicate rows:", len(data) - data["order_id"].nunique())
    print("IDs with conflicting business values:", len(conflicts))

    for order_id, columns in conflicts[:5]:
        print("Conflict:", order_id, "| Different:", columns)