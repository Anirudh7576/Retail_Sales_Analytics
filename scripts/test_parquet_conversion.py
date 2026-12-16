import pandas as pd
from pathlib import Path

# Source CSV
csv_file = Path(
    "data/generated/transactions/orders/"
    "orders_20261123_164930_050077.csv"
)

# Destination Parquet
parquet_file = Path(
    "data/generated/transactions/orders/"
    "orders_test.parquet"
)

# Read CSV
df = pd.read_csv(csv_file)

# Convert to Parquet
df.to_parquet(
    parquet_file,
    engine="pyarrow",
    index=False,
    compression="snappy"
)

# Verify the generated file
parquet_df = pd.read_parquet(parquet_file)

print("Parquet conversion successful.")
print("CSV records:", len(df))
print("Parquet records:", len(parquet_df))
print("Parquet columns:", len(parquet_df.columns))
print("File size:", parquet_file.stat().st_size, "bytes")

assert len(df) == len(parquet_df), "Record count mismatch!"
assert list(df.columns) == list(parquet_df.columns), "Column mismatch!"

print("Parquet validation successful.")

