
import streamlit as st
import pandas as pd
import plotly.express as px

# PAGE CONFIG
st.set_page_config(
    page_title="IPL Analytics Dashboard",
    page_icon="🏏",
    layout="wide"
)

# LOAD DATA
deliveries = pd.read_csv("deliveries.csv")

# CLEAN DATA
for col in ["batsman_runs", "total_runs", "extra_runs"]:
    deliveries[col] = pd.to_numeric(
        deliveries[col], errors="coerce"
    ).fillna(0)

deliveries["extras_type"] = (
    deliveries["extras_type"]
    .fillna("")
    .astype(str)
    .str.lower()
    .str.strip()
)

deliveries["dismissal_kind"] = (
    deliveries["dismissal_kind"]
    .fillna("")
    .astype(str)
    .str.lower()
    .str.strip()
)

deliveries["player_dismissed"] = (
    deliveries["player_dismissed"].fillna("")
)

# TITLE
st.title("🏏 IPL DATA ANALYTICS DASHBOARD")
st.markdown("### Complete Batting & Bowling Performance")

# SIDEBAR
st.sidebar.title("Dashboard Filters")

teams = sorted(
    set(deliveries["batting_team"].dropna()) |
    set(deliveries["bowling_team"].dropna())
)

selected_team = st.sidebar.selectbox(
    "Select Team",
    ["All"] + teams
)

if selected_team == "All":
    batting_data = deliveries.copy()
    bowling_data = deliveries.copy()
else:
    batting_data = deliveries[
        deliveries["batting_team"] == selected_team
    ].copy()

    bowling_data = deliveries[
        deliveries["bowling_team"] == selected_team
    ].copy()

# OVERVIEW
st.header("📊 IPL Overview")

c1, c2, c3 = st.columns(3)

c1.metric("Total Matches", deliveries["match_id"].nunique())
c2.metric("Total Teams", len(teams))
c3.metric("Total Players", deliveries["batter"].nunique())

st.divider()

# ==================================
# BATTING ANALYSIS
# ==================================

st.header("🏏 BATTING STATISTICS")

runs = batting_data.groupby("batter")["batsman_runs"].sum()

innings = batting_data.groupby("batter")["match_id"].nunique()

dismissals = (
    batting_data[batting_data["player_dismissed"] != ""]
    .groupby("player_dismissed")
    .size()
)

# Balls faced (exclude wides)
balls_faced = (
    batting_data[batting_data["extras_type"] != "wides"]
    .groupby("batter")
    .size()
)

fours = (
    batting_data[batting_data["batsman_runs"] == 4]
    .groupby("batter")
    .size()
)

sixes = (
    batting_data[batting_data["batsman_runs"] == 6]
    .groupby("batter")
    .size()
)

# BATTING TABLE
batting = pd.DataFrame({
    "Runs": runs,
    "Innings": innings,
    "Dismissals": dismissals,
    "Balls Faced": balls_faced,
    "Fours": fours,
    "Sixes": sixes
}).fillna(0)

batting.index.name = "batter"

batting["Not Outs"] = (
    batting["Innings"] - batting["Dismissals"]
).clip(lower=0)

batting["Average"] = (
    batting["Runs"] /
    batting["Dismissals"].replace(0, float("nan"))
).round(2)

batting["Strike Rate"] = (
    batting["Runs"] * 100 /
    batting["Balls Faced"].replace(0, float("nan"))
).round(2)

# TOP 10 BATSMEN
st.subheader("🏆 Top 10 Run Scorers")

top_batsmen = (
    batting.sort_values("Runs", ascending=False)
    .head(10)
    .reset_index()
)

fig1 = px.bar(
    top_batsmen,
    x="batter",
    y="Runs",
    color="Runs",
    text="Runs",
    title="Top 10 IPL Batsmen"
)

st.plotly_chart(fig1, use_container_width=True)

# COMPLETE BATTING TABLE
st.subheader("📋 Complete Batting Records")

st.dataframe(
    batting.sort_values("Runs", ascending=False),
    use_container_width=True
)

st.divider()

# ==================================
# BOWLING ANALYSIS
# ==================================

st.header("🎯 BOWLING STATISTICS")

# LEGAL BALLS
illegal_types = [
    "wides", "noballs", "wide", "noball",
    "no ball", "no-ball"
]

legal_data = bowling_data[
    ~bowling_data["extras_type"].isin(illegal_types)
]

balls_bowled = legal_data.groupby("bowler").size()

# BOWLER WICKETS
valid_wickets = [
    "bowled",
    "caught",
    "caught and bowled",
    "lbw",
    "stumped",
    "hit wicket"
]

wicket_data = bowling_data[
    bowling_data["dismissal_kind"].isin(valid_wickets)
]

wickets = wicket_data.groupby("bowler").size()

# RUNS CONCEDED
non_bowler_extras = [
    "byes", "legbyes", "penalty",
    "bye", "legbye"
]

runs_data = bowling_data.copy()

runs_data["Runs Conceded"] = runs_data["total_runs"].where(
    ~runs_data["extras_type"].isin(non_bowler_extras),
    0
)

runs_conceded = (
    runs_data.groupby("bowler")["Runs Conceded"].sum()
)

# BOWLING TABLE
bowling = pd.DataFrame({
    "Balls Bowled": balls_bowled,
    "Wickets": wickets,
    "Runs Conceded": runs_conceded
}).fillna(0)

bowling.index.name = "bowler"

bowling["Overs"] = (
    bowling["Balls Bowled"] // 6
    + (bowling["Balls Bowled"] % 6) / 10
).round(1)

bowling["Economy"] = (
    bowling["Runs Conceded"] * 6 /
    bowling["Balls Bowled"].replace(0, float("nan"))
).round(2)

bowling["Average"] = (
    bowling["Runs Conceded"] /
    bowling["Wickets"].replace(0, float("nan"))
).round(2)

bowling["Strike Rate"] = (
    bowling["Balls Bowled"] /
    bowling["Wickets"].replace(0, float("nan"))
).round(2)

# TOP 10 BOWLERS
st.subheader("🏆 Top 10 Wicket Takers")

top_bowlers = (
    bowling.sort_values("Wickets", ascending=False)
    .head(10)
    .reset_index()
)

fig2 = px.bar(
    top_bowlers,
    x="bowler",
    y="Wickets",
    color="Wickets",
    text="Wickets",
    title="Top 10 IPL Bowlers"
)

st.plotly_chart(fig2, use_container_width=True)

# COMPLETE BOWLING TABLE
st.subheader("📋 Complete Bowling Records")

st.dataframe(
    bowling.sort_values("Wickets", ascending=False),
    use_container_width=True
)

# FINAL MESSAGE
st.divider()

st.success(
    "IPL Dashboard Successfully Loaded! "
    "Batting and Bowling Analysis Available."
)
