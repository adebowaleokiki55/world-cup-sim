import pandas as pd
import math

K = 20
START_RATING = 1500

def expected(r_a, r_b):
    return 1 / (1 + 10 ** ((r_b - r_a) / 400))


def build_elo(path="data/results.csv"):
    df = pd.read_csv(path)

    ratings = {}

    def get(team):
        return ratings.get(team, START_RATING)

    for _, row in df.iterrows():
        home = row["home_team"]
        away = row["away_team"]
        hs = row["home_score"]
        as_ = row["away_score"]

        r_home = get(home)
        r_away = get(away)

        exp_home = expected(r_home, r_away)
        exp_away = 1 - exp_home

        if hs > as_:
            score_home, score_away = 1, 0
        elif hs < as_:
            score_home, score_away = 0, 1
        else:
            score_home, score_away = 0.5, 0.5

        ratings[home] = r_home + K * (score_home - exp_home)
        ratings[away] = r_away + K * (score_away - exp_away)

    return ratings