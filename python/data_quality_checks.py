import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

matches = pd.read_csv(
    os.path.join(BASE_DIR, "data/raw/matches.csv")
)

deliveries = pd.read_csv(
    os.path.join(BASE_DIR, "data/raw/deliveries.csv")
)

print("\n========== MATCH ANALYSIS ==========")

# Seasons
print("\nAvailable Seasons:")
print(sorted(matches["season"].unique()))

# Matches per season
print("\nMatches Per Season:")
print(matches.groupby("season")["matchId"].count())

# Match outcomes
print("\nMatch Outcomes:")
print(matches["outcome"].value_counts(dropna=False))

# Teams
print("\nUnique Teams:")
print(sorted(set(matches["team1"]) | set(matches["team2"])))


print("\n========== DELIVERY ANALYSIS ==========")

# Innings distribution
print("\nInnings Distribution:")
print(deliveries["inning"].value_counts().sort_index())

# Dismissal types
print("\nDismissal Types:")
print(deliveries["dismissal_kind"].value_counts(dropna=False))

# Extras distribution
print("\nExtras:")
print(deliveries[["isWide", "isNoBall", "Byes",
                  "LegByes", "Penalty"]].sum())

# Duplicate records
print("\nDuplicate Delivery Records:")
print(
    deliveries[deliveries.duplicated(keep=False)]
    .to_string(index=False)
)

# Check match IDs without corresponding match records
print("\nUnmatched Delivery Match IDs:")

print(
    len(
        set(deliveries["matchId"]) -
        set(matches["matchId"])
    )
)

# Check match IDs without deliveries
print("\nMatches Without Deliveries:")

print(
    len(
        set(matches["matchId"]) -
        set(deliveries["matchId"])
    )
)

print("\n========== ANALYSIS COMPLETE ==========")