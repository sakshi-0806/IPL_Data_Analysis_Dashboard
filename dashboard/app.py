import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="IPL Data Analytics Dashboard",
    page_icon="🏏",
    layout="wide"
)
st.markdown("""
<style>

.main {
    background-color: #f8f9fa;
}

h1 {
    color: #0E4D92;
    text-align: center;
}

h3 {
    color: #1E88E5;
}

section[data-testid="stSidebar"] {
    background-color: #E3F2FD;
}

</style>
""", unsafe_allow_html=True)


# Title
st.title("🏏 IPL Data Analytics Dashboard")

st.markdown("""
### Welcome to the IPL Data Analytics Dashboard 📊

Analyze IPL matches using interactive charts and filters.

- 📅 Filter by Season
- 👥 Filter by Team
- 📈 Interactive Analytics
- 📥 Download Filtered Data
""")

# Load Dataset
matches = pd.read_csv("dataset/matches.csv")
deliveries = pd.read_csv("dataset/deliveries.csv")

# =========================
# Sidebar Filters
# =========================
st.sidebar.title("🏏 IPL Dashboard")

page = st.sidebar.radio(
    "Go To",
    ["Dashboard"]
)

st.sidebar.title("🏏 IPL Filters")

# Season Filter
season = st.sidebar.selectbox(
    "Select Season",
    sorted(matches["season"].unique())
)
filtered_matches = matches[matches["season"] == season]
filtered_deliveries = deliveries[
    deliveries["match_id"].isin(filtered_matches["id"])
]

# Team Filter
teams = sorted(pd.concat([matches["team1"], matches["team2"]]).unique())

team = st.sidebar.selectbox(
    "Select Team",
    teams
)

# Apply Team Filter
filtered_matches = filtered_matches[
    (filtered_matches["team1"] == team) |
    (filtered_matches["team2"] == team)
]

filtered_deliveries = deliveries[
    deliveries["match_id"].isin(filtered_matches["id"])
]

st.success("✅ Dataset Loaded Successfully!")
st.download_button(
    label="📥 Download Filtered Matches CSV",
    data=filtered_matches.to_csv(index=False),
    file_name="filtered_matches.csv",
    mime="text/csv"
)
st.markdown("---")

st.markdown("""
### 👋 Welcome to IPL Data Analytics Dashboard

This dashboard allows you to:

- 📅 Filter matches by Season
- 👥 Filter matches by Team
- 📊 View Interactive Graphs
- 📥 Download Filtered Data
- 🏆 Analyze IPL Statistics
""")

if page == "Dashboard":

    # ==========================
    # Summary Cards
    # ==========================
    st.subheader("📊 IPL Summary")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("🏏 Total Matches", filtered_matches.shape[0])

    with col2:
        st.metric("📅 Selected Season", season)

    with col3:
        teams = pd.concat([
            filtered_matches["team1"],
            filtered_matches["team2"]
        ]).nunique()

        st.metric("👥 Total Teams", teams)

    with col4:
        st.metric("🏟️ Total Venues", filtered_matches["venue"].nunique())

    # ==========================
    # Dataset Preview
    # ==========================
    st.subheader("Matches Dataset")
    st.dataframe(filtered_matches.head())

    st.subheader("Deliveries Dataset")
    st.dataframe(filtered_deliveries.head())

    st.markdown("---")

    # ==========================
    # IPL Analysis Graphs
    # ==========================
    st.subheader("📈 IPL Analysis Graphs")

    # --------------------------
    # Row 1
    # --------------------------
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("🏆 Winner Analysis")

        winner_count = (
            filtered_matches["winner"]
            .value_counts()
            .reset_index()
        )

        winner_count.columns = ["Team", "Wins"]

        fig = px.bar(
            winner_count,
            x="Team",
            y="Wins",
            text="Wins",
            color="Wins",
            title="Matches Won by Teams"
        )

        fig.update_layout(xaxis_tickangle=-45)

        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.subheader("🏅 Top Player of the Match")

        pom = (
            filtered_matches["player_of_match"]
            .value_counts()
            .head(10)
            .reset_index()
        )

        pom.columns = ["Player", "Awards"]

        fig = px.bar(
            pom,
            x="Player",
            y="Awards",
            text="Awards",
            color="Awards",
            title="Top 10 Player of the Match Winners"
        )

        fig.update_layout(xaxis_tickangle=-45)

        st.plotly_chart(fig, use_container_width=True)

    # --------------------------
    # Row 2
    # --------------------------
    col3, col4 = st.columns(2)

    with col3:
        st.subheader("🏏 Top Run Scorers")

        top_runs = (
            filtered_deliveries.groupby("batsman")["batsman_runs"]
            .sum()
            .sort_values(ascending=False)
            .head(10)
            .reset_index()
        )

        top_runs.columns = ["Batsman", "Runs"]

        fig = px.bar(
            top_runs,
            x="Batsman",
            y="Runs",
            text="Runs",
            color="Runs",
            title="Top 10 Run Scorers"
        )

        fig.update_layout(xaxis_tickangle=-45)

        st.plotly_chart(fig, use_container_width=True)

    with col4:
        st.subheader("🎯 Top Wicket Takers")

        wickets = filtered_deliveries[
            filtered_deliveries["player_dismissed"].notna()
        ]

        top_wickets = (
            wickets.groupby("bowler")
            .size()
            .sort_values(ascending=False)
            .head(10)
            .reset_index(name="Wickets")
        )

        fig = px.bar(
            top_wickets,
            x="bowler",
            y="Wickets",
            text="Wickets",
            color="Wickets",
            title="Top 10 Wicket Takers"
        )

        fig.update_layout(xaxis_tickangle=-45)

        st.plotly_chart(fig, use_container_width=True)

    # --------------------------
    # Row 3 (Images)
    # --------------------------
    col5, col6 = st.columns(2)

    with col5:
        st.subheader("💥 Top Six Hitters")

        sixes = (
            filtered_deliveries[filtered_deliveries["batsman_runs"] == 6]
            .groupby("batsman")
            .size()
            .sort_values(ascending=False)
            .head(10)
            .reset_index(name="Sixes")
        )

        fig = px.bar(
            sixes,
            x="batsman",
            y="Sixes",
            text="Sixes",
            color="Sixes",
            title="Top 10 Six Hitters"
        )

        fig.update_layout(xaxis_tickangle=-45)

        st.plotly_chart(fig, use_container_width=True)

    with col6:
        st.subheader("🏏 Top Four Hitters")

        fours = (
            filtered_deliveries[filtered_deliveries["batsman_runs"] == 4]
            .groupby("batsman")
            .size()
            .sort_values(ascending=False)
            .head(10)
            .reset_index(name="Fours")
        )

        fig = px.bar(
            fours,
            x="batsman",
            y="Fours",
            text="Fours",
            color="Fours",
            title="Top 10 Four Hitters"
        )

        fig.update_layout(xaxis_tickangle=-45)

        st.plotly_chart(fig, use_container_width=True)

    # --------------------------
    # Row 4 (Images)
    # --------------------------
    col7, col8 = st.columns(2)

    with col7:
        st.subheader("🪙 Toss Decision")

        toss = (
            filtered_matches["toss_decision"]
            .value_counts()
            .reset_index()
        )

        toss.columns = ["Decision", "Count"]

        fig = px.pie(
            toss,
            names="Decision",
            values="Count",
            title="Toss Decision Distribution",
            hole=0.4
        )

        st.plotly_chart(fig, use_container_width=True)

    with col8:
        st.subheader("🏟️ Top Stadiums")

        stadiums = (
            filtered_matches["venue"]
            .value_counts()
            .head(10)
            .reset_index()
        )

        stadiums.columns = ["Stadium", "Matches"]

        fig = px.bar(
            stadiums,
            x="Stadium",
            y="Matches",
            text="Matches",
            color="Matches",
            title="Top 10 Stadiums by Matches"
        )

        fig.update_layout(xaxis_tickangle=-45)

        st.plotly_chart(fig, use_container_width=True)

    # --------------------------
    # Row 5 (Images)
    # --------------------------
    col9, col10 = st.columns(2)

    with col9:
        st.subheader("📈 Season-wise Matches")

        season_matches = (
            matches.groupby("season")
            .size()
            .reset_index(name="Matches")
        )

        fig = px.line(
            season_matches,
            x="season",
            y="Matches",
            markers=True,
            title="Matches Played in Each Season"
        )

        st.plotly_chart(fig, use_container_width=True)

    with col10:
        st.subheader("🏆 Season Winners")

        season_winners = (
            matches.sort_values("season")
            .groupby("season")
            .last()[["winner"]]
            .reset_index()
        )

        fig = px.bar(
            season_winners,
            x="season",
            y="winner",
            color="winner",
            title="IPL Season Winners"
        )

        st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

st.markdown(
    """
    <center>
        <h4>🏏 IPL Data Analytics Dashboard</h4>
        <p>Developed by <b>Sakshi Patil</b> ❤️ using Python, Pandas, Plotly & Streamlit</p>
    </center>
    """,
    unsafe_allow_html=True
)