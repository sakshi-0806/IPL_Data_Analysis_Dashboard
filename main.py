import pandas as pd
import matplotlib.pyplot as plt

# Load datasets
matches = pd.read_csv("dataset/matches.csv")
deliveries = pd.read_csv("dataset/deliveries.csv")

# Display first 5 rows
print("===== MATCHES DATA =====")
print(matches.head())

print("\n===== DELIVERIES DATA =====")
print(deliveries.head())

print("\n========== MATCHES INFO ==========")
print(matches.info())

print("\n========== DELIVERIES INFO ==========")
print(deliveries.info())

print("\nMatches Shape :", matches.shape)
print("Deliveries Shape :", deliveries.shape)

print("\nMatch Columns")
print(matches.columns)

print("\nDeliveries Columns")
print(deliveries.columns)

print("\nMissing Values in Matches")
print(matches.isnull().sum())

print("\n========== BASIC ANALYSIS ==========")

# Total Matches
print("Total Matches :", matches.shape[0])

# Total Seasons
print("Total Seasons :", matches["season"].nunique())

# Seasons List
seasons = sorted(matches["season"].astype(int).unique())
print("Seasons :", seasons)

# Total Teams
teams = pd.concat([matches["team1"], matches["team2"]]).unique()

print("Total Teams :", len(teams))
print("Teams List :")
print(sorted(teams))

print("\n========== WINNER ANALYSIS ==========")

winner_count = matches["winner"].value_counts()
team_short = {
    "Mumbai Indians": "MI",
    "Chennai Super Kings": "CSK",
    "Kolkata Knight Riders": "KKR",
    "Royal Challengers Bangalore": "RCB",
    "Kings XI Punjab": "KXIP",
    "Punjab Kings": "PBKS",
    "Rajasthan Royals": "RR",
    "Delhi Daredevils": "DD",
    "Delhi Capitals": "DC",
    "Sunrisers Hyderabad": "SRH",
    "Deccan Chargers": "DCG",
    "Gujarat Lions": "GL",
    "Pune Warriors": "PW",
    "Kochi Tuskers Kerala": "KTK",
    "Rising Pune Supergiant": "RPS",
    "Rising Pune Supergiants": "RPS"
}

winner_count.index = winner_count.index.map(team_short)
print(winner_count)

plt.figure(figsize=(8,5))

winner_count.plot(
    kind="bar",
    color="skyblue",
    edgecolor="black"
)

plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.title("IPL Matches Won by Each Team (2008-2019)", fontsize=14, fontweight="bold")
plt.xlabel("Teams")
plt.ylabel("Wins")

plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.xticks(rotation=0, fontsize=10)

ax = plt.gca()
for i in ax.patches:
    ax.text(
        i.get_x() + i.get_width() / 2,
        i.get_height() + 1,
        str(int(i.get_height())),
        ha="center",
        fontsize=9
    )

plt.tight_layout()
plt.savefig("graphs/winner_analysis.png", dpi=300)
plt.show()


print("\n========== PLAYER OF THE MATCH ANALYSIS ==========")

player_count = matches["player_of_match"].value_counts().head(10)

print(player_count)

plt.figure(figsize=(8,5))

player_count.plot(
    kind="bar",
    color="orange",
    edgecolor="black"
)

plt.title("Top 10 Player of the Match", fontsize=14, fontweight="bold")
plt.xlabel("Players")
plt.ylabel("Awards")

plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.xticks(rotation=30, fontsize=9)

ax = plt.gca()

for i in ax.patches:
    ax.text(
        i.get_x() + i.get_width()/2,
        i.get_height()+0.2,
        str(int(i.get_height())),
        ha="center",
        fontsize=9
    )

plt.tight_layout()
plt.savefig("graphs/player_of_match.png", dpi=300)
plt.show()



print("\n========== TOP 10 RUN SCORERS ==========")

top_runs = deliveries.groupby("batsman")["batsman_runs"].sum().sort_values(ascending=False).head(10)

print(top_runs)

plt.figure(figsize=(8,5))

top_runs.plot(
    kind="bar",
    color="green",
    edgecolor="black"
)

plt.title("Top 10 Run Scorers", fontsize=14, fontweight="bold")
plt.xlabel("Batsman")
plt.ylabel("Runs")

plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.xticks(rotation=30, fontsize=9)

ax = plt.gca()

for i in ax.patches:
    ax.text(
        i.get_x() + i.get_width()/2,
        i.get_height()+20,
        str(int(i.get_height())),
        ha="center",
        fontsize=9
    )

plt.tight_layout()
plt.savefig("graphs/top_run_scorers.png", dpi=300)
plt.show()


print("\n========== TOP 10 WICKET TAKERS ==========")

wickets = deliveries[deliveries["dismissal_kind"].notna()]

top_wickets = wickets.groupby("bowler").size().sort_values(ascending=False).head(10)

print(top_wickets)

plt.figure(figsize=(8,5))

top_wickets.plot(
    kind="bar",
    color="red",
    edgecolor="black"
)

plt.title("Top 10 Wicket Takers", fontsize=14, fontweight="bold")
plt.xlabel("Bowler")
plt.ylabel("Wickets")

plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.xticks(rotation=30, fontsize=9)

ax = plt.gca()

for bar in ax.patches:
    ax.text(
        bar.get_x() + bar.get_width()/2,
        bar.get_height() + 1,
        str(int(bar.get_height())),
        ha="center",
        fontsize=9
    )

plt.tight_layout()
plt.savefig("graphs/top_wicket_takers.png", dpi=300)
plt.show()

print("\n========== TOP 10 SIX HITTERS ==========")

top_sixes = deliveries[deliveries["batsman_runs"] == 6] \
    .groupby("batsman").size() \
    .sort_values(ascending=False).head(10)

print(top_sixes)

plt.figure(figsize=(8,5))

top_sixes.plot(
    kind="bar",
    color="purple",
    edgecolor="black"
)

plt.title("Top 10 Six Hitters", fontsize=14, fontweight="bold")
plt.xlabel("Batsman")
plt.ylabel("Sixes")

plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.xticks(rotation=30, fontsize=9)

ax = plt.gca()

for bar in ax.patches:
    ax.text(
        bar.get_x() + bar.get_width()/2,
        bar.get_height() + 2,
        str(int(bar.get_height())),
        ha="center",
        fontsize=9
    )

plt.tight_layout()
plt.savefig("graphs/top_six_hitters.png", dpi=300)
plt.show()

print("\n========== TOP 10 FOUR HITTERS ==========")

top_fours = deliveries[deliveries["batsman_runs"] == 4] \
    .groupby("batsman").size() \
    .sort_values(ascending=False).head(10)

print(top_fours)

plt.figure(figsize=(8,5))

top_fours.plot(
    kind="bar",
    color="gold",
    edgecolor="black"
)

plt.title("Top 10 Four Hitters", fontsize=14, fontweight="bold")
plt.xlabel("Batsman")
plt.ylabel("Fours")

plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.xticks(rotation=30, fontsize=9)

ax = plt.gca()

for bar in ax.patches:
    ax.text(
        bar.get_x() + bar.get_width()/2,
        bar.get_height()+5,
        str(int(bar.get_height())),
        ha="center",
        fontsize=9
    )

plt.tight_layout()
plt.savefig("graphs/top_four_hitters.png", dpi=300)
plt.show()

print("\n========== TOSS DECISION ANALYSIS ==========")

toss = matches["toss_decision"].value_counts()

print(toss)

plt.figure(figsize=(6,4))

toss.plot(
    kind="pie",
    autopct="%1.1f%%",
    startangle=90,
    colors=["skyblue", "orange"]
)

plt.title("Toss Decision Analysis", fontsize=14, fontweight="bold")

plt.ylabel("")

plt.tight_layout()
plt.savefig("graphs/toss_decision.png", dpi=300)
plt.show()


print("\n========== TOP 10 STADIUMS ==========")

top_venues = matches["venue"].value_counts().head(10)

print(top_venues)

plt.figure(figsize=(9,5))

top_venues.plot(
    kind="bar",
    color="teal",
    edgecolor="black"
)

plt.title("Top 10 Stadiums by Matches Hosted", fontsize=14, fontweight="bold")
plt.xlabel("Venue")
plt.ylabel("Matches")

plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.xticks(rotation=35, ha="right", fontsize=9)

ax = plt.gca()

for bar in ax.patches:
    ax.text(
        bar.get_x() + bar.get_width()/2,
        bar.get_height()+1,
        str(int(bar.get_height())),
        ha="center",
        fontsize=9
    )

plt.tight_layout()
plt.savefig("graphs/top_stadiums.png", dpi=300)
plt.show()

print("\n========== SEASON WISE MATCHES ==========")

season_matches = matches.groupby("season").size()

print(season_matches)

plt.figure(figsize=(8,5))

season_matches.plot(
    kind="line",
    marker="o",
    linewidth=2
)

plt.title("Season-wise IPL Matches", fontsize=14, fontweight="bold")
plt.xlabel("Season")
plt.ylabel("Number of Matches")

plt.grid(True, linestyle="--", alpha=0.5)

plt.tight_layout()
plt.savefig("graphs/season_wise_matches.png", dpi=300)
plt.show()

print("\n========== SEASON WINNERS ==========")

season_winner = matches.drop_duplicates(subset=["season"], keep="last")

print(season_winner[["season", "winner"]])


plt.figure(figsize=(8,5))

plt.bar(
    season_winner["season"].astype(str),
    [1] * len(season_winner),
    color="green",
    edgecolor="black"
)

plt.title("IPL Winners by Season", fontsize=14, fontweight="bold")
plt.xlabel("Season")
plt.ylabel("Winner")

plt.yticks([])

for i, winner in enumerate(season_winner["winner"]):
    plt.text(
        i,
        1.02,
        winner,
        rotation=90,
        ha="center",
        fontsize=8
    )

plt.tight_layout()
plt.savefig("graphs/season_winners.png", dpi=300)
plt.show()





