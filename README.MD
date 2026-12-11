#  IPL Performance Analytics Dashboard

An end-to-end data analytics project that transforms historical Indian Premier League (IPL) data into meaningful insights using **Python, Pandas, MySQL, SQL and Power BI**.

The project focuses on analyzing batting and bowling performances, identifying top players, exploring season-wise trends and comparing individual players through an interactive Power BI dashboard.

---

##  Dashboard Preview

### 1. IPL Overview
![IPL Overview](powerbi/screenshots/01_IPL_Overview.png)

Provides a high-level overview of IPL statistics, including total matches, seasons, runs, wickets and top-performing players.

### 2. Player Performance
![Player Performance](powerbi/screenshots/02_Player_Performance.png)

Allows users to explore individual player statistics and analyze their performance across different IPL seasons.

### 3. Player Comparison
![Player Comparison](powerbi/screenshots/03_Player_Comparison.png)

Enables users to independently select two players and compare their runs and wickets.

---

##  Project Objectives

- Analyze historical IPL batting and bowling performances.
- Identify the highest run scorers and wicket takers.
- Explore season-wise performance trends.
- Calculate important cricket performance metrics.
- Build an interactive dashboard for data exploration.
- Develop an end-to-end data analytics workflow.

---

##  Tech Stack

| Technology | Usage |
|---|---|
| Python | Data processing and analysis |
| Pandas | Data cleaning and manipulation |
| MySQL | Database management |
| SQL | Analytical queries and views |
| Power BI | Interactive dashboard |
| DAX | Dynamic measures and comparisons |
| Git & GitHub | Version control |

---

##  Project Structure

```text
IPL-Performance-Analytics/
│
├── data/
│   ├── raw/
│   └── cleaned/
│
├── python/
│   ├── data_inspection.py
│   ├── data_quality_checks.py
│   ├── advanced_checks.py
│   ├── data_cleaning.py
│   ├── batting_analysis.py
│   ├── bowling_analysis.py
│   └── load_to_mysql.py
│
├── sql/
│   ├── 01_player_analytics.sql
│   └── 02_analytics_views.sql
│
├── powerbi/
│   ├── IPL_Performance_Analytics.pbix
│   └── screenshots/
│
├── documentation/
│   ├── data_quality_report.txt
│   └── dashboard_design.md
│
├── README.md
└── requirements.txt
```

---

##  Project Workflow

### 1. Data Collection
Historical IPL match and ball-by-ball delivery datasets were obtained from Kaggle.

### 2. Data Inspection and Cleaning
Python and Pandas were used to:
- Inspect dataset structure and data types.
- Identify missing values and duplicate records.
- Clean and standardize column names.
- Handle missing values in extras-related columns.
- Add calculated columns such as `total_runs` and `is_super_over`.
- Generate a data quality report.

### 3. Batting Analysis
Calculated player-level batting statistics:
- Total runs
- Innings
- Not-outs
- Dismissals
- Batting average
- Strike rate
- Fours and sixes

### 4. Bowling Analysis
Calculated player-level bowling statistics:
- Wickets
- Runs conceded
- Legal balls
- Economy rate
- Bowling average
- Bowling strike rate

### 5. MySQL Database
Cleaned datasets and calculated statistics were loaded into MySQL.

SQL queries and analytical views were created to retrieve player rankings and season-wise performance statistics.

### 6. Power BI Dashboard
Power BI was connected to MySQL to develop three interactive dashboard pages using visualizations, slicers, relationships and DAX measures.

---

##  Key Analytical Results

Based on the processed dataset:

### Top Batting Performers

| Player | Runs |
|---|---:|
| V Kohli | 7,263 |
| S Dhawan | 6,617 |
| DA Warner | 6,397 |
| RG Sharma | 6,211 |
| SK Raina | 5,528 |

### Top Bowling Performers

| Player | Wickets |
|---|---:|
| YS Chahal | 187 |
| DJ Bravo | 183 |
| PP Chawla | 179 |
| A Mishra | 173 |
| R Ashwin | 171 |

*These results reflect the dataset used in this project, which contains matches through the 2023 season.*

---

## 🗄️ Database

**Database Name:** `ipl_analytics`

Main tables:
- `matches`
- `batting_stats`
- `bowling_stats`

Analytical views:
- `vw_top_batsmen`
- `vw_top_bowlers`
- `vw_season_batting`
- `vw_season_bowling`

---

##  Setup and Execution

### Prerequisites

- Python 3
- MySQL Server
- MySQL Workbench
- Power BI Desktop
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/Ashwani0044/IPL-Performance-Analytics
cd IPL-Performance-Analytics
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Prepare the Dataset

Download the IPL dataset from Kaggle and place the required CSV files inside:

```text
data/raw/
```

Use these filenames:

```text
matches.csv
deliveries.csv
```

### 5. Run Python Scripts

Execute the scripts from the project root in the following order:

```bash
python python/data_inspection.py
python python/data_quality_checks.py
python python/advanced_checks.py
python python/data_cleaning.py
python python/batting_analysis.py
python python/bowling_analysis.py
```

### 6. Configure MySQL

Create the database:

```sql
CREATE DATABASE ipl_analytics;
USE ipl_analytics;
```

Create the required tables using the project's database schema, then execute the SQL analytics scripts.

### 7. Load Data into MySQL

Run:

```bash
python python/load_to_mysql.py
```

Provide your MySQL credentials when prompted.

### 8. Open the Power BI Dashboard

Open:

```text
powerbi/IPL_Performance_Analytics.pbix
```

Configure the MySQL connection if necessary.

---

## Important Data Considerations

- Super Overs are excluded from standard batting and bowling statistics.
- Wide deliveries are excluded from batting balls faced.
- Wides and no-balls are excluded from legal balls bowled.
- Byes and leg-byes are not charged to the bowler.
- Only recognized bowler-dismissal types are counted as wickets.
- Historical team-name variations are preserved in the cleaned data.
- Missing information is handled according to the nature of each column.

---

## Future Improvements

- Add team-wise performance analysis.
- Introduce advanced player performance metrics.
- Add match-level analysis and score predictions.
- Develop a web-based version of the dashboard.
- Automate data updates for future IPL seasons.

---

## Author

**Ashwani Bhardwaj**

Computer Science Engineering Student

Interested in Data Analytics, Software Development and Cloud Computing.

---

⭐ If you find this project interesting, consider giving the repository a star!