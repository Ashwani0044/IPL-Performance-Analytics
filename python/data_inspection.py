import pandas as pd
import os

# project root directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Dataset paths
MATCHES_PATH = os.path.join(BASE_DIR, "data", "raw", "matches.csv")
DELIVERIES_PATH = os.path.join(BASE_DIR, "data", "raw", "deliveries.csv")


def inspect_dataset(file_path, dataset_name):

    print("\n" + "=" * 60)
    print(f"INSPECTING: {dataset_name}")
    print("=" * 60)

    # Load dataset
    df = pd.read_csv(file_path)

    # Basic information
    print("\n1. Dataset Shape:")
    print(df.shape)

    print("\n2. Column Names:")
    print(df.columns.tolist())

    print("\n3. Data Types:")
    print(df.dtypes)

    print("\n4. First 5 Records:")
    print(df.head())

    print("\n5. Missing Values:")
    print(df.isnull().sum())

    print("\n6. Duplicate Records:")
    print(df.duplicated().sum())

    print("\n7. Statistical Summary:")
    print(df.describe(include="all").T)

    print("\n8. Dataset Information:")
    df.info()


# Inspect both datasets
inspect_dataset(MATCHES_PATH, "MATCHES")
inspect_dataset(DELIVERIES_PATH, "DELIVERIES")