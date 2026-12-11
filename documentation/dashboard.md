# IPL Performance Analytics Dashboard

## Overview

The IPL Performance Analytics Dashboard is an interactive data visualization project designed to analyze player performances and historical trends in the Indian Premier League (IPL).

The dashboard was developed using Microsoft Power BI, with data processed using Python and stored and analyzed using MySQL.

## Dashboard Pages

### 1. IPL Overview

Provides a high-level overview of IPL statistics.

**Key Performance Indicators:**
- Total Matches
- Total Seasons
- Total Runs
- Total Wickets

**Visualizations:**
- Top 10 Run Scorers in IPL History
- Top 10 Wicket Takers in IPL History
- Season-wise Runs Trend
- Season-wise Wickets Trend

### 2. Player Performance

Provides an interactive analysis of an individual player's performance.

**Features:**
- Player selection slicer
- Total Runs
- Batting Average
- Strike Rate
- Total Wickets
- Runs scored across seasons
- Wickets taken across seasons
- Batting average across seasons
- Bowling economy across seasons

### 3. Player Comparison

Allows users to compare two IPL players independently.

**Features:**
- Independent Player A and Player B selection
- Player name cards
- Runs comparison chart
- Wickets comparison chart

Disconnected selection tables and DAX measures are used to support independent player selection.

## Tools and Technologies

| Technology | Purpose |
|---|---|
| Python | Data cleaning and preprocessing |
| Pandas | Data manipulation and analysis |
| MySQL | Data storage and SQL analytics |
| SQL | Queries and analytical views |
| Power BI | Interactive dashboard development |
| DAX | Measures and dynamic comparisons |
| VS Code | Development environment |
| Git & GitHub | Version control and project hosting |

## Data Pipeline

1. IPL dataset collected from Kaggle.
2. Data inspected and quality checks performed using Python.
3. Missing values, duplicate records and data types handled during preprocessing.
4. Batting and bowling statistics calculated using Python.
5. Cleaned datasets loaded into MySQL.
6. SQL queries and views created for analytical reporting.
7. MySQL data imported into Power BI.
8. Interactive dashboard pages developed using Power BI and DAX.

## Key Analytical Areas

- Historical batting performance
- Historical bowling performance
- Season-wise player statistics
- Top-performing players
- Individual player analysis
- Head-to-head player comparison

## Project Objective

The objective of this project is to transform raw IPL data into meaningful insights through data cleaning, SQL-based analysis and interactive visualizations.