import pandas as pd
from sqlalchemy import create_engine, URL
from getpass import getpass

# ==========================================
# 1. MYSQL CONNECTION
# ==========================================

print("===== IPL ANALYTICS: MYSQL DATA LOADER =====\n")

username = input("MySQL username (default: root): ").strip() or "root"
password = getpass("Enter MySQL password: ")

# URL.create safely handles special characters in passwords.
connection_url = URL.create(
    drivername="mysql+pymysql",
    username=username,
    password=password,
    host="localhost",
    port=3306,
    database="ipl_analytics"
)

try:
    engine = create_engine(connection_url)

    # Test database connection
    with engine.connect() as connection:
        print("\nMySQL connection successful!")

except Exception as e:
    print("\nDatabase connection failed!")
    print(e)
    raise SystemExit(1)


# ==========================================
# 2. LOAD MATCH DATA
# ==========================================

print("\nLoading match data...")

matches = pd.read_csv("data/cleaned/matches_cleaned.csv")

# Select only the columns required by our MySQL table.
matches = matches[
    [
        "matchid",
        "season",
        "date",
        "venue",
        "city",
        "team1",
        "team2",
        "toss_winner",
        "toss_decision",
        "winner",
        "player_of_match",
        "outcome"
    ]
].copy()

# Rename date to match_date to match the SQL schema.
matches.rename(
    columns={"date": "match_date"},
    inplace=True
)

matches["match_date"] = pd.to_datetime(
    matches["match_date"],
    errors="coerce"
).dt.date

matches["matchid"] = matches["matchid"].astype("int64")


# ==========================================
# 3. LOAD BATTING STATISTICS
# ==========================================

print("Loading batting statistics...")

# Overall career statistics
batting_overall = pd.read_csv(
    "data/cleaned/batting_stats_overall.csv"
)

batting_overall["season"] = None

# Season-wise statistics
batting_season = pd.read_csv(
    "data/cleaned/batting_stats_by_season.csv"
)

# Combine both datasets
batting = pd.concat(
    [batting_overall, batting_season],
    ignore_index=True
)

# Match CSV column names with MySQL column names.
# Combine the overall and season-wise rank columns.
batting["player_rank"] = (
    batting["overall_rank"].fillna(batting["season_rank"])
)

# Rename batsman column.
batting = batting.rename(
    columns={"batsman": "player_name"}
)

# Remove the original rank columns.
batting.drop(
    columns=["overall_rank", "season_rank"],
    inplace=True
)

batting = batting[
    [
        "player_name",
        "season",
        "innings",
        "runs",
        "not_outs",
        "dismissals",
        "balls_faced",
        "fours",
        "sixes",
        "batting_average",
        "strike_rate",
        "boundary_percentage",
        "player_rank"
    ]
]


# ==========================================
# 4. LOAD BOWLING STATISTICS
# ==========================================

print("Loading bowling statistics...")

# Overall career statistics
bowling_overall = pd.read_csv(
    "data/cleaned/bowling_stats_overall.csv"
)

bowling_overall["season"] = None

# Season-wise statistics
bowling_season = pd.read_csv(
    "data/cleaned/bowling_stats_by_season.csv"
)

# Combine both datasets
bowling = pd.concat(
    [bowling_overall, bowling_season],
    ignore_index=True
)

# Combine the overall and season-wise rank columns.
bowling["player_rank"] = (
    bowling["overall_rank"].fillna(bowling["season_rank"])
)

# Rename bowler column.
bowling = bowling.rename(
    columns={"bowler": "player_name"}
)

# Remove the original rank columns.
bowling.drop(
    columns=["overall_rank", "season_rank"],
    inplace=True
)

bowling = bowling[
    [
        "player_name",
        "season",
        "innings",
        "wickets",
        "runs_conceded",
        "legal_balls",
        "economy",
        "bowling_average",
        "bowling_strike_rate",
        "player_rank"
    ]
]


# ==========================================
# 5. INSERT DATA INTO MYSQL
# ==========================================

print("\nPreparing database tables...")

try:
    # Clear existing data so rerunning this script
    # does not create duplicate records.
    with engine.begin() as connection:
        connection.exec_driver_sql(
            "DELETE FROM batting_stats"
        )

        connection.exec_driver_sql(
            "DELETE FROM bowling_stats"
        )

        connection.exec_driver_sql(
            "DELETE FROM matches"
        )

    print("Existing table data cleared.")

    # Insert match data
    matches.to_sql(
        name="matches",
        con=engine,
        if_exists="append",
        index=False,
        chunksize=500
    )

    print(f"Matches inserted: {len(matches)}")

    # Insert batting data
    batting.to_sql(
        name="batting_stats",
        con=engine,
        if_exists="append",
        index=False,
        chunksize=500
    )

    print(f"Batting records inserted: {len(batting)}")

    # Insert bowling data
    bowling.to_sql(
        name="bowling_stats",
        con=engine,
        if_exists="append",
        index=False,
        chunksize=500
    )

    print(f"Bowling records inserted: {len(bowling)}")

    print("\nAll data loaded successfully!")

except Exception as e:
    print("\nError while loading data:")
    print(e)

finally:
    engine.dispose()


# ==========================================
# 6. SUMMARY
# ==========================================

print("\n========== DATA LOADING SUMMARY ==========")

print(f"Matches: {len(matches)}")
print(f"Batting records: {len(batting)}")
print(f"Bowling records: {len(bowling)}")

print("\nMySQL data loading completed.")