# =========================================
# Day 3 — Pandas Project
# IPL Match Data Explorer
# =========================================

# Import Libraries
import pandas as pd

# -----------------------------------------
# LOAD DATASET
# -----------------------------------------

# Replace with your dataset path
# Example:
# "matches.csv"

df = pd.read_csv("matches.csv")

# -----------------------------------------
# BASIC DATA EXPLORATION
# -----------------------------------------

print("\n===== FIRST 5 ROWS =====")
print(df.head())

print("\n===== DATASET INFO =====")
print(df.info())

print("\n===== STATISTICAL SUMMARY =====")
print(df.describe())

# -----------------------------------------
# TOTAL MATCHES PLAYED EACH SEASON
# -----------------------------------------

matches_per_season = df["season"].value_counts().sort_index()

print("\n===== MATCHES PLAYED EACH SEASON =====")
print(matches_per_season)

# -----------------------------------------
# TEAM WITH MOST MATCH WINS
# -----------------------------------------

most_wins = df["winner"].value_counts()

print("\n===== TEAM WITH MOST WINS =====")
print(most_wins)

top_team = most_wins.idxmax()

print("\nMost Successful Team:", top_team)

# -----------------------------------------
# MATCHES PLAYED AT A SPECIFIC VENUE
# -----------------------------------------

venue_name = "Wankhede Stadium"

venue_matches = df[df["venue"] == venue_name]

print(f"\n===== MATCHES PLAYED AT {venue_name} =====")
print(venue_matches)

# -----------------------------------------
# TOP 5 PLAYERS WITH MOST
# PLAYER OF THE MATCH AWARDS
# -----------------------------------------

top_players = df["player_of_match"].value_counts().head(5)

print("\n===== TOP 5 PLAYER OF THE MATCH WINNERS =====")
print(top_players)

# -----------------------------------------
# CHECK NULL VALUES
# -----------------------------------------

print("\n===== NULL VALUES =====")
print(df.isnull().sum())

# -----------------------------------------
# DROP INCOMPLETE ROWS
# -----------------------------------------

clean_df = df.dropna()

print("\n===== DATASET AFTER DROPPING NULL VALUES =====")
print(clean_df.info())

# =========================================
# BONUS CHALLENGE
# WIN % WHEN BATTING FIRST VS FIELDING FIRST
# =========================================

# Team batting first wins
batting_first_wins = df[df["win_by_runs"] > 0]["winner"].value_counts()

# Team fielding first wins
fielding_first_wins = df[df["win_by_wickets"] > 0]["winner"].value_counts()

# Total wins
total_wins = df["winner"].value_counts()

# Create Summary DataFrame
summary = pd.DataFrame({
    "Batting First Wins": batting_first_wins,
    "Fielding First Wins": fielding_first_wins,
    "Total Wins": total_wins
}).fillna(0)

# Win Percentages
summary["Batting First Win %"] = (
    summary["Batting First Wins"] / summary["Total Wins"]
) * 100

summary["Fielding First Win %"] = (
    summary["Fielding First Wins"] / summary["Total Wins"]
) * 100

# Sort by total wins
summary = summary.sort_values(
    by="Total Wins",
    ascending=False
)

print("\n===== WIN PERCENTAGES =====")
print(summary)

# -----------------------------------------
# SAVE CLEANED DATASET (OPTIONAL)
# -----------------------------------------

clean_df.to_csv("cleaned_matches.csv", index=False)

print("\nCleaned dataset saved successfully!")