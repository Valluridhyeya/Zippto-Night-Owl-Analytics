
import pandas as pd
import os

data_folder = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

file_path = os.path.join(
    data_folder,
    "cleaned_data",
    "orders_cleaned.csv"
)

orders = pd.read_csv(file_path)

print("=" * 60)
print("       SOURCE-WISE TIMESTAMP ANALYSIS")
print("=" * 60)

# Check timestamp examples for each source
for source in orders["source_system"].unique():

    subset = orders[
        orders["source_system"] == source
    ]

    print("\nSOURCE SYSTEM:", source)
    print("-" * 40)

    print("Total orders:", len(subset))

    print("\nTimestamp examples:")
    print(
        subset["created_at"]
        .head(10)
        .to_string(index=False)
    )

    # Count timestamps ending with Z
    utc_count = subset["created_at"].str.endswith(
        "Z", na=False
    ).sum()

    print("\nTimestamps ending with Z:", utc_count)

    print(
        "Timestamps without Z:",
        len(subset) - utc_count
    )

print("\n" + "=" * 60)
print("       ANALYSIS COMPLETED")
print("=" * 60)
