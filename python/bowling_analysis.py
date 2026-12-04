import pandas as pd
import numpy as np

# --------------------------------------------------
# 1. LOAD CLEANED DATA
# --------------------------------------------------

deliveries = pd.read_csv("data/cleaned/deliveries_cleaned.csv")
matches = pd.read_csv("data/cleaned/matches_cleaned.csv")

# Exclude Super Overs
deliveries = deliveries[deliveries["is_super_over"] == False].copy()

# Attach season information
matches = matches[["matchid", "season"]].drop_duplicates(subset="matchid")

deliveries = deliveries.merge(matches, on="matchid", how="left")


# --------------------------------------------------
# 2. CALCULATE BOWLING METRICS PER DELIVERY
# --------------------------------------------------

# A legal delivery is neither a wide nor a no-ball.
deliveries["legal_ball"] = (
    (deliveries["iswide"] == 0) &
    (deliveries["isnoball"] == 0)
).astype(int)

# Bowler-conceded runs:
# Batter runs + wide runs + no-ball runs.
# Byes, leg-byes and penalty runs are not charged
# to the bowler.
deliveries["bowler_runs"] = (
    deliveries["batsman_runs"] +
    deliveries["iswide"] +
    deliveries["isnoball"]
)

# Dismissals that count as bowler wickets.
bowler_wicket_types = [
    "bowled",
    "caught",
    "caught and bowled",
    "lbw",
    "stumped",
    "hit wicket"
]

deliveries["bowler_wicket"] = (
    deliveries["dismissal_kind"]
    .str.lower()
    .isin(bowler_wicket_types)
).astype(int)


# --------------------------------------------------
# 3. CALCULATE BOWLING STATISTICS PER INNINGS
# --------------------------------------------------

innings_stats = deliveries.groupby(
    ["matchid", "inning", "season", "bowler"],
    as_index=False
).agg(
    runs_conceded=("bowler_runs", "sum"),
    legal_balls=("legal_ball", "sum"),
    wickets=("bowler_wicket", "sum")
)


# --------------------------------------------------
# 4. CALCULATE SEASON-WISE BOWLING STATISTICS
# --------------------------------------------------

season_stats = innings_stats.groupby(
    ["season", "bowler"],
    as_index=False
).agg(
    innings=("matchid", "count"),
    runs_conceded=("runs_conceded", "sum"),
    legal_balls=("legal_balls", "sum"),
    wickets=("wickets", "sum")
)

# Overs are stored as legal balls / 6

# Economy = Runs conceded / Overs
season_stats["economy"] = np.where(
    season_stats["legal_balls"] > 0,
    (season_stats["runs_conceded"] * 6) /
    season_stats["legal_balls"],
    np.nan
)

# Bowling average = Runs conceded / Wickets
season_stats["bowling_average"] = np.where(
    season_stats["wickets"] > 0,
    season_stats["runs_conceded"] /
    season_stats["wickets"],
    np.nan
)

# Bowling strike rate = Legal balls / Wickets
season_stats["bowling_strike_rate"] = np.where(
    season_stats["wickets"] > 0,
    season_stats["legal_balls"] /
    season_stats["wickets"],
    np.nan
)

# Rank by wickets, with equal wickets receiving equal rank.
season_stats["season_rank"] = (
    season_stats.groupby("season")["wickets"]
    .rank(method="dense", ascending=False)
)


# --------------------------------------------------
# 5. CALCULATE OVERALL BOWLING STATISTICS
# --------------------------------------------------

overall_stats = innings_stats.groupby(
    "bowler",
    as_index=False
).agg(
    innings=("matchid", "count"),
    runs_conceded=("runs_conceded", "sum"),
    legal_balls=("legal_balls", "sum"),
    wickets=("wickets", "sum")
)



overall_stats["economy"] = np.where(
    overall_stats["legal_balls"] > 0,
    (overall_stats["runs_conceded"] * 6) /
    overall_stats["legal_balls"],
    np.nan
)

overall_stats["bowling_average"] = np.where(
    overall_stats["wickets"] > 0,
    overall_stats["runs_conceded"] /
    overall_stats["wickets"],
    np.nan
)

overall_stats["bowling_strike_rate"] = np.where(
    overall_stats["wickets"] > 0,
    overall_stats["legal_balls"] /
    overall_stats["wickets"],
    np.nan
)

# Overall bowling rank
overall_stats["overall_rank"] = (
    overall_stats["wickets"]
    .rank(method="dense", ascending=False)
)


# --------------------------------------------------
# 6. ROUND DECIMAL VALUES
# --------------------------------------------------

for df in [season_stats, overall_stats]:
    df["economy"] = df["economy"].round(2)
    df["bowling_average"] = df["bowling_average"].round(2)
    df["bowling_strike_rate"] = (
        df["bowling_strike_rate"].round(2)
    )


# --------------------------------------------------
# 7. SORT AND SAVE RESULTS
# --------------------------------------------------

season_stats = season_stats.sort_values(
    ["season", "wickets"],
    ascending=[True, False]
)

overall_stats = overall_stats.sort_values(
    ["wickets", "economy"],
    ascending=[False, True]
)

season_stats.to_csv(
    "data/cleaned/bowling_stats_by_season.csv",
    index=False
)

overall_stats.to_csv(
    "data/cleaned/bowling_stats_overall.csv",
    index=False
)


# --------------------------------------------------
# 8. DISPLAY TOP PERFORMERS
# --------------------------------------------------

print("\n========== TOP 10 BOWLERS OVERALL ==========\n")

print(
    overall_stats[
        [
            "bowler",
            "wickets",
            "innings",
            "runs_conceded",
            "legal_balls",
            "economy",
            "bowling_average",
            "bowling_strike_rate"
        ]
    ].head(10).to_string(index=False)
)

print("\nBowling analysis completed successfully!")
print("Generated:")
print("- bowling_stats_by_season.csv")
print("- bowling_stats_overall.csv")