import pandas as pd
import os

# ==========================================
# IPL DATA CLEANING PIPELINE
# ==========================================

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

RAW_DIR = os.path.join(BASE_DIR, "data", "raw")
CLEAN_DIR = os.path.join(BASE_DIR, "data", "cleaned")

os.makedirs(CLEAN_DIR, exist_ok=True)


# ==========================================
#  LOAD DATA
# ==========================================

matches = pd.read_csv(os.path.join(RAW_DIR, "matches.csv"))

deliveries = pd.read_csv(os.path.join(RAW_DIR, "deliveries.csv"))

print("Datasets loaded successfully!")


# ==========================================
#  CLEAN MATCH DATA
# ==========================================

print("\nCleaning match data...")

matches.columns = matches.columns.str.strip().str.lower()

# Convert date into datetime format
matches["date"] = pd.to_datetime(matches["date"], errors="coerce")

# Remove duplicate matches based on matchId
matches.drop_duplicates(subset=["matchid"], inplace=True)

# Standardize text columns
text_columns = matches.select_dtypes(include=["object", "str"]).columns

for col in text_columns:
    matches[col] = matches[col].apply(
        lambda x: x.strip() if isinstance(x, str) else x
    )

# Preserve missing winners and other legitimate NULL values

print("Match data cleaned!")


# ==========================================
#  CLEAN DELIVERY DATA
# ==========================================

print("\nCleaning delivery data...")

deliveries.columns = deliveries.columns.str.strip().str.lower()

# Remove exact duplicate deliveries
initial_rows = len(deliveries)

deliveries.drop_duplicates(inplace=True)

duplicates_removed = initial_rows - len(deliveries)

print("Duplicates removed:", duplicates_removed)


# Convert date
deliveries["date"] = pd.to_datetime(
    deliveries["date"], errors="coerce"
)


# Handle missing extras indicators
extras_columns = [
    "iswide",
    "isnoball",
    "byes",
    "legbyes",
    "penalty"
]

for col in extras_columns:
    deliveries[col] = deliveries[col].fillna(0)


# Standardize player and team names
name_columns = [
    "batting_team",
    "bowling_team",
    "batsman",
    "non_striker",
    "bowler",
    "player_dismissed"
]

for col in name_columns:
    deliveries[col] = deliveries[col].apply(
        lambda x: x.strip() if isinstance(x, str) else x
    )


# Identify Super Overs
deliveries["is_super_over"] = deliveries["inning"] > 2


# Calculate total runs
deliveries["total_runs"] = (
    deliveries["batsman_runs"] + deliveries["extras"]
)


print("Delivery data cleaned!")


# ==========================================
#  DATA QUALITY REPORT
# ==========================================

report = []

report.append("IPL DATA QUALITY REPORT")
report.append("=" * 40)

report.append(f"\nMatches records: {len(matches)}")
report.append(f"Delivery records: {len(deliveries)}")

report.append(
    f"\nRemaining match duplicates: {matches.duplicated().sum()}"
)

report.append(
    f"Remaining delivery duplicates: {deliveries.duplicated().sum()}"
)

report.append(
    f"\nSuper Over deliveries: {deliveries['is_super_over'].sum()}"
)

report.append("\nMissing values in Matches:")
report.append(matches.isnull().sum().to_string())

report.append("\nMissing values in Deliveries:")
report.append(deliveries.isnull().sum().to_string())


# Save report
report_path = os.path.join(
    BASE_DIR, "documentation", "data_quality_report.txt"
)

with open(report_path, "w", encoding="utf-8") as file:
    file.write("\n".join(report))


# ==========================================
#  EXPORT CLEANED DATA
# ==========================================

matches.to_csv(
    os.path.join(CLEAN_DIR, "matches_cleaned.csv"),
    index=False
)

deliveries.to_csv(
    os.path.join(CLEAN_DIR, "deliveries_cleaned.csv"),
    index=False
)


print("\n================================")
print("DATA CLEANING COMPLETED!")
print("================================")

print("Matches:", len(matches))
print("Deliveries:", len(deliveries))
print("Duplicates removed:", duplicates_removed)

print("\nCleaned files saved successfully!")