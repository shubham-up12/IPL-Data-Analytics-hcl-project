
import pandas as pd
import numpy as np
print("IPL CRICKET PLAYER PERFORMANCE DASHBOARD")
print("-----------------------------------------")

# Load IPL datasets
matches = pd.read_csv("dataset/matches.csv")
deliveries = pd.read_csv("dataset/deliveries.csv")

# Display match data
print("\nMATCHES DATA:")
print(matches.head())

# Display ball-by-ball data
print("\nDELIVERIES DATA:")
print(deliveries.head())

# Check dataset size
print("\nDataset Information:")
print("Total Matches:", len(matches))
print("Total Deliveries:", len(deliveries))

print("\nDATASET LOADED SUCCESSFULLY!")

# Check dataset dimensions
print("\n========== DATASET SIZE ==========")

print("Matches rows and columns:", matches.shape)
print("Deliveries rows and columns:", deliveries.shape)

# Check missing values
print("\n========== MISSING VALUES ==========")

print("Matches missing values:")
print(matches.isnull().sum())

print("\nDeliveries missing values:")
print(deliveries.isnull().sum())

# Check column names
print("\n========== COLUMN NAMES ==========")

print("Matches:", matches.columns.tolist())
print("Deliveries:", deliveries.columns.tolist())

# =====================================
# STEP 7: IPL PLAYER RUNS ANALYSIS
# =====================================

print("\n========== TOP 10 BATSMEN ==========")

# Calculate total runs scored by each batsman
player_runs = deliveries.groupby("batter")["batsman_runs"].sum()

# Sort players by total runs
top_10_players = player_runs.sort_values(
    ascending=False
).head(10)

print(top_10_players)

# Save player performance to CSV
top_10_players.to_csv(
    "dataset/top_10_batsmen.csv"
)

print("\nTop 10 batsmen analysis completed!")

# =====================================
# STEP 8: BATTING PERFORMANCE ANALYSIS
# =====================================

# Total runs by each player
total_runs = deliveries.groupby("batter")["batsman_runs"].sum()

# Count balls faced (exclude wides)
balls_faced = deliveries[
    deliveries["extras_type"] != "wides"
].groupby("batter")["ball"].count()

# Count dismissals (exclude run outs, retired hurt, etc.)
dismissed = deliveries[
    (deliveries["player_dismissed"].notna()) &
    (~deliveries["dismissal_kind"].isin(
        ["run out", "retired hurt", "obstructing the field", "retired out"]
    ))
].groupby("player_dismissed").size()

# Calculate batting statistics
batting_stats = pd.DataFrame({
    "Total_Runs": total_runs,
    "Balls_Faced": balls_faced,
    "Dismissals": dismissed
}).fillna(0)

# Calculate batting average
batting_stats["Batting_Average"] = np.where(
    batting_stats["Dismissals"] > 0,
    batting_stats["Total_Runs"] / batting_stats["Dismissals"],
    np.nan
)

# Calculate strike rate
batting_stats["Strike_Rate"] = np.where(
    batting_stats["Balls_Faced"] > 0,
    batting_stats["Total_Runs"] / batting_stats["Balls_Faced"] * 100,
    0
)

# Display top players
print("\n========== TOP 10 BATSMEN ==========")

print(
    batting_stats.sort_values(
        "Total_Runs", ascending=False
    ).head(10).round(2)
)

# Save results
batting_stats.to_csv("dataset/batting_performance.csv")

print("\nBatting performance analysis completed!")

# =====================================
# STEP 8: BATTING PERFORMANCE ANALYSIS
# =====================================

# Total runs by each player
total_runs = deliveries.groupby("batter")["batsman_runs"].sum()

# Count balls faced (exclude wides)
balls_faced = deliveries[
    deliveries["extras_type"] != "wides"
].groupby("batter")["ball"].count()

# Count dismissals (exclude run outs, retired hurt, etc.)
dismissed = deliveries[
    (deliveries["player_dismissed"].notna()) &
    (~deliveries["dismissal_kind"].isin(
        ["run out", "retired hurt", "obstructing the field", "retired out"]
    ))
].groupby("player_dismissed").size()

# Calculate batting statistics
batting_stats = pd.DataFrame({
    "Total_Runs": total_runs,
    "Balls_Faced": balls_faced,
    "Dismissals": dismissed
}).fillna(0)

# Calculate batting average
batting_stats["Batting_Average"] = np.where(
    batting_stats["Dismissals"] > 0,
    batting_stats["Total_Runs"] / batting_stats["Dismissals"],
    np.nan
)

# Calculate strike rate
batting_stats["Strike_Rate"] = np.where(
    batting_stats["Balls_Faced"] > 0,
    batting_stats["Total_Runs"] / batting_stats["Balls_Faced"] * 100,
    0
)

# Display top players
print("\n========== TOP 10 BATSMEN ==========")

print(
    batting_stats.sort_values(
        "Total_Runs", ascending=False
    ).head(10).round(2)
)

# Save results
batting_stats.to_csv("dataset/batting_performance.csv")

print("\nBatting performance analysis completed!")

# ==========================================
# STEP 9: BOWLING PERFORMANCE ANALYSIS
# ==========================================

print("\n========== BOWLING PERFORMANCE ==========")

# Dismissals credited to bowlers
valid_dismissals = [
    "bowled",
    "caught",
    "caught and bowled",
    "lbw",
    "stumped",
    "hit wicket"
]

# Calculate wickets
wickets = deliveries[
    deliveries["dismissal_kind"].isin(valid_dismissals)
].groupby("bowler").size()

# Calculate legal balls
legal_balls = deliveries[
    ~deliveries["extras_type"].isin(["wides", "noballs"])
].groupby("bowler").size()

# Calculate total runs conceded
total_runs = deliveries.groupby("bowler")["total_runs"].sum()

# Exclude byes and legbyes from bowler's runs
excluded_runs = deliveries[
    deliveries["extras_type"].isin(["byes", "legbyes"])
].groupby("bowler")["total_runs"].sum()

runs_conceded = total_runs.subtract(
    excluded_runs, fill_value=0
)

# Create bowling performance table
bowling_stats = pd.DataFrame({
    "Wickets": wickets,
    "Legal_Balls": legal_balls,
    "Runs_Conceded": runs_conceded
}).fillna(0)

# Calculate economy rate
bowling_stats["Economy_Rate"] = np.where(
    bowling_stats["Legal_Balls"] > 0,
    bowling_stats["Runs_Conceded"] /
    bowling_stats["Legal_Balls"] * 6,
    0
)

# Sort top 10 bowlers by wickets
top_bowlers = bowling_stats.sort_values(
    by="Wickets",
    ascending=False
).head(10)

# Display results
print("\nTOP 10 BOWLERS:")
print(top_bowlers.round(2))

# Save bowling performance
bowling_stats.to_csv(
    "dataset/bowling_performance.csv"
)

print("\nBowling analysis completed successfully!")
