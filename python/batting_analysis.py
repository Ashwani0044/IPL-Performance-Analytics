import pandas as pd
import numpy as np

# --------------------------------------------------
# 1. LOAD CLEANED DATA
# --------------------------------------------------

deliveries = pd.read_csv("data/cleaned/deliveries_cleaned.csv")
matches = pd.read_csv("data/cleaned/matches_cleaned.csv")

# Remove Super Over deliveries
deliveries = deliveries[deliveries["is_super_over"] == False].copy()

# Keep only the columns needed from matches
matches = matches[["matchid", "season"]].drop_duplicates(subset="matchid")

# Attach season information to every delivery
deliveries = deliveries.merge(matches, on="matchid", how="left")


# --------------------------------------------------
# 2. CALCULATE BATTING STATISTICS PER INNINGS
# --------------------------------------------------

# A batter faces a ball unless it is a wide.
deliveries["balls_faced"] = (deliveries["iswide"] == 0).astype(int)

# Count boundaries using runs scored by the batter,
# not total runs including extras.
deliveries["fours"] = (deliveries["batsman_runs"] == 4).astype(int)
deliveries["sixes"] = (deliveries["batsman_runs"] == 6).astype(int)

# A dismissal counts when the batter is the player dismissed.
deliveries["dismissed"] = (
    deliveries["player_dismissed"] == deliveries["batsman"]
).astype(int)

# Group deliveries into individual batting innings.
innings_stats = deliveries.groupby(
    ["matchid", "inning", "season", "batsman"],
    as_index=False
).agg(
    runs=("batsman_runs", "sum"),
    balls_faced=("balls_faced", "sum"),
    fours=("fours", "sum"),
    sixes=("sixes", "sum"),
    dismissals=("dismissed", "sum")
)


# --------------------------------------------------
# 3. CALCULATE SEASON-WISE PLAYER STATISTICS
# --------------------------------------------------

season_stats = innings_stats.groupby(
    ["season", "batsman"],
    as_index=False
).agg(
    innings=("matchid", "count"),
    runs=("runs", "sum"),
    balls_faced=("balls_faced", "sum"),
    fours=("fours", "sum"),
    sixes=("sixes", "sum"),
    dismissals=("dismissals", "sum")
)

# Not-outs = Innings - Dismissals
season_stats["not_outs"] = (
    season_stats["innings"] - season_stats["dismissals"]
)

# Batting average = Runs / Dismissals
season_stats["batting_average"] = np.where(
    season_stats["dismissals"] > 0,
    season_stats["runs"] / season_stats["dismissals"],
    np.nan
)

# Strike rate = (Runs / Balls Faced) * 100
season_stats["strike_rate"] = np.where(
    season_stats["balls_faced"] > 0,
    (season_stats["runs"] / season_stats["balls_faced"]) * 100,
    np.nan
)

# Boundary percentage
season_stats["boundary_runs"] = (
    season_stats["fours"] * 4 + season_stats["sixes"] * 6
)

season_stats["boundary_percentage"] = np.where(
    season_stats["runs"] > 0,
    (season_stats["boundary_runs"] / season_stats["runs"]) * 100,
    0
)

# Rank players within each season by runs.
season_stats["season_rank"] = (
    season_stats.groupby("season")["runs"]
    .rank(method="dense", ascending=False)
)


# --------------------------------------------------
# 4. CALCULATE OVERALL PLAYER STATISTICS
# --------------------------------------------------

overall_stats = innings_stats.groupby(
    "batsman",
    as_index=False
).agg(
    innings=("matchid", "count"),
    runs=("runs", "sum"),
    balls_faced=("balls_faced", "sum"),
    fours=("fours", "sum"),
    sixes=("sixes", "sum"),
    dismissals=("dismissals", "sum")
)

overall_stats["not_outs"] = (
    overall_stats["innings"] - overall_stats["dismissals"]
)

overall_stats["batting_average"] = np.where(
    overall_stats["dismissals"] > 0,
    overall_stats["runs"] / overall_stats["dismissals"],
    np.nan
)

overall_stats["strike_rate"] = np.where(
    overall_stats["balls_faced"] > 0,
    (overall_stats["runs"] / overall_stats["balls_faced"]) * 100,
    np.nan
)

overall_stats["boundary_runs"] = (
    overall_stats["fours"] * 4 + overall_stats["sixes"] * 6
)

overall_stats["boundary_percentage"] = np.where(
    overall_stats["runs"] > 0,
    (overall_stats["boundary_runs"] / overall_stats["runs"]) * 100,
    0
)

# Overall batting rank
overall_stats["overall_rank"] = (
    overall_stats["runs"]
    .rank(method="dense", ascending=False)
)


# --------------------------------------------------
# 5. ROUND DECIMAL VALUES
# --------------------------------------------------

for df in [season_stats, overall_stats]:
    df["batting_average"] = df["batting_average"].round(2)
    df["strike_rate"] = df["strike_rate"].round(2)
    df["boundary_percentage"] = df["boundary_percentage"].round(2)


# --------------------------------------------------
# 6. SORT AND SAVE RESULTS
# --------------------------------------------------

season_stats = season_stats.sort_values(
    ["season", "runs"],
    ascending=[True, False]
)

overall_stats = overall_stats.sort_values(
    "runs",
    ascending=False
)

season_stats.to_csv(
    "data/cleaned/batting_stats_by_season.csv",
    index=False
)

overall_stats.to_csv(
    "data/cleaned/batting_stats_overall.csv",
    index=False
)


# --------------------------------------------------
# 7. DISPLAY TOP PERFORMERS
# --------------------------------------------------

print("\n========== TOP 10 BATSMEN OVERALL ==========\n")

print(
    overall_stats[
        [
            "batsman",
            "runs",
            "innings",
            "not_outs",
            "batting_average",
            "strike_rate",
            "fours",
            "sixes"
        ]
    ].head(10).to_string(index=False)
)

print("\nBatting analysis completed successfully!")
print("Generated:")
print("- batting_stats_by_season.csv")
print("- batting_stats_overall.csv")