
import pandas as pd

# Standard city mapping
city_mapping = {
    "blr": "Bengaluru",
    "bangalore": "Bengaluru",
    "bengaluru": "Bengaluru",

    "bombay": "Mumbai",
    "mumbai": "Mumbai",

    "gurgaon": "Gurugram",
    "gurugram": "Gurugram",

    "hyd": "Hyderabad",
    "hyderabad": "Hyderabad"
}

# Files containing city information
files = {
    "orders_timestamp_processed.csv": "orders_standardized.csv",
    "customers_cleaned.csv": "customers_standardized.csv",
    "stores_cleaned.csv": "stores_standardized.csv",
    "riders_cleaned.csv": "riders_standardized.csv"
}

print("=" * 60)
print("STANDARDIZING CITY NAMES")
print("=" * 60)

for input_file, output_file in files.items():

    df = pd.read_csv("cleaned_data/" + input_file)

    if "city" in df.columns:

        df["city"] = (
            df["city"]
            .astype("string")
            .str.strip()
            .str.lower()
            .map(city_mapping)
        )

        print("\nFile:", input_file)
        print("Unique standardized cities:")
        print(sorted(df["city"].dropna().unique()))

    df.to_csv("cleaned_data/" + output_file, index=False)

    print("Saved:", output_file)

print("\n" + "=" * 60)
print("CITY STANDARDIZATION COMPLETED")
print("=" * 60)
