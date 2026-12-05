USE ipl_analytics;

CREATE OR REPLACE VIEW vw_top_batsmen AS
SELECT
    player_name,
    runs,
    innings,
    not_outs,
    batting_average,
    strike_rate,
    fours,
    sixes,
    player_rank
FROM batting_stats
WHERE season IS NULL;


CREATE OR REPLACE VIEW vw_top_bowlers AS
SELECT
    player_name,
    wickets,
    innings,
    runs_conceded,
    legal_balls,
    economy,
    bowling_average,
    bowling_strike_rate,
    player_rank
FROM bowling_stats
WHERE season IS NULL;



CREATE OR REPLACE VIEW vw_season_batting AS
SELECT
    season,
    player_name,
    innings,
    runs,
    batting_average,
    strike_rate,
    fours,
    sixes,
    player_rank
FROM batting_stats
WHERE season IS NOT NULL;




CREATE OR REPLACE VIEW vw_season_bowling AS
SELECT
    season,
    player_name,
    innings,
    wickets,
    runs_conceded,
    legal_balls,
    economy,
    bowling_average,
    bowling_strike_rate,
    player_rank
FROM bowling_stats
WHERE season IS NOT NULL;