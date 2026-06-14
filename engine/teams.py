import pandas as pd

def load_all_teams(path="data/results.csv"):
    df = pd.read_csv(path)

    home = df["home_team"].unique().tolist()
    away = df["away_team"].unique().tolist()

    teams = sorted(list(set(home + away)))

    return teams