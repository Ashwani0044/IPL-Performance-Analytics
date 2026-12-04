import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

matches = pd.read_csv(
    os.path.join(BASE_DIR, "data/raw/matches.csv")
)

deliveries = pd.read_csv(
    os.path.join(BASE_DIR, "data/raw/deliveries.csv")
)

print("\n===== SUPER OVER INVESTIGATION =====")

super_over_matches = deliveries[
    deliveries["inning"] > 2
]["matchId"].unique()

print("Matches containing innings above 2:")
print(len(super_over_matches))

print("\nSuper Over Match IDs:")
print(super_over_matches)

print("\nCorresponding match details:")

print(
    matches[matches["matchId"].isin(super_over_matches)][
        ["matchId", "season", "team1", "team2", "winner"]
    ].to_string(index=False)
)


print("\n===== DELIVERY VALIDATION =====")

print("\nTotal runs distribution:")

deliveries["total_runs"] = (
    deliveries["batsman_runs"] + deliveries["extras"]
)

print(deliveries["total_runs"].describe())


print("\nInvalid match references:")
print(
    len(
        set(deliveries["matchId"]) -
        set(matches["matchId"])
    )
)


print("\nDuplicate count:")
print(deliveries.duplicated().sum())


print("\n===== TEAM NAME CHECK =====")

print(
    sorted(
        set(deliveries["batting_team"]) |
        set(deliveries["bowling_team"])
    )
)


print("\n===== CHECK COMPLETE =====")