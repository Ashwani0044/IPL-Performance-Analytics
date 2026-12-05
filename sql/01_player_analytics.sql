USE ipl_analytics;

SELECT
    player_name,
    runs,
    innings,
    batting_average,
    strike_rate,
    fours,
    sixes,
    player_rank
FROM batting_stats
WHERE season IS NULL
ORDER BY runs DESC
LIMIT 10;


SELECT
    player_name,
    wickets,
    innings,
    runs_conceded,
    economy,
    bowling_average,
    bowling_strike_rate
FROM bowling_stats
WHERE season IS NULL
ORDER BY wickets DESC
LIMIT 10;


SELECT
    player_name,
    runs,
    innings,
    batting_average,
    strike_rate
FROM batting_stats
WHERE season IS NULL
AND runs >= 1000
ORDER BY batting_average DESC
LIMIT 10;


SELECT
    player_name,
    wickets,
    legal_balls,
    economy,
    bowling_average
FROM bowling_stats
WHERE season IS NULL
AND legal_balls >= 500
ORDER BY economy ASC
LIMIT 10;



SELECT
    season,
    player_name,
    runs,
    batting_average,
    strike_rate,
    player_rank
FROM batting_stats
WHERE season IS NOT NULL
AND player_rank <= 5
ORDER BY season, player_rank;



SELECT
    season,
    player_name,
    wickets,
    economy,
    bowling_average,
    player_rank
FROM bowling_stats
WHERE season IS NOT NULL
AND player_rank <= 5
ORDER BY season, player_rank;