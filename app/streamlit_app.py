import streamlit as st
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from engine.data_loader import load_data
from engine.ratings import build_ratings
from engine.match import predict_match
from engine.tournament import simulate_knockout

st.title("🏆 World Cup Prediction Engine (Simple)")


results = load_data()


ratings = build_ratings(results)

teams = list(ratings.keys())

tab1, tab2 = st.tabs(["⚽ Match Predictor", "🏆 Tournament"])

# MATCH 
with tab1:
    team_a = st.selectbox("Team A", teams)
    team_b = st.selectbox("Team B", teams)

    if st.button("Predict Match"):
        w1, draw, w2 = predict_match(team_a, team_b, ratings)

        st.write(f"{team_a}: {round(w1 * 100, 2)}%")
        st.write(f"Draw: {round(draw * 100, 2)}%")
        st.write(f"{team_b}: {round(w2 * 100, 2)}%")

#  TOURNAMENT 
with tab2:
    selected = st.multiselect("Select Teams", teams, default=teams[:16])

    if st.button("Simulate Tournament"):
        winner = simulate_knockout(selected, ratings)
        st.success(f"🏆 Winner: {winner}")