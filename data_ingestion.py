
import pandas as pd
from pathlib import Path

# Dataset directory
DATA_DIR = Path("data/raw")

# Find all CSV files
csv_files = sorted(DATA_DIR.glob("*.csv"))

print(f"Total CSV datasets found: {len(csv_files)}")

# Load and inspect each dataset
for file in csv_files:
    print("\n" + "=" * 70)
    print(f"DATASET: {file.name}")
    print("=" * 70)

    try:
        df = pd.read_csv(file)

        # Dataset dimensions
        print("\n1. SHAPE:")
        print(df.shape)

        # Column data types
        print("\n2. DATA TYPES:")
        print(df.dtypes)

        # First five records
        print("\n3. FIRST FIVE ROWS:")
        print(df.head())

        # Data quality checks
        print("\n4. DATA QUALITY:")
        print("Missing values:")
        print(df.isnull().sum())

        print("\nDuplicate rows:", df.duplicated().sum())

        if df.empty:
            print("ANOMALY: Dataset is empty.")

        if df.isnull().values.any():
            print("ANOMALY: Missing values detected.")

        if df.duplicated().any():
            print("ANOMALY: Duplicate rows detected.")

    except Exception as e:
        print(f"ERROR loading {file.name}: {e}")

print("\n" + "=" * 70)
print("DATA INGESTION COMPLETED")
print("=" * 70)
