import os
import pandas as pd

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
PATH = os.path.join(BASE_DIR, "data", "results.csv")

def load_data():
    df = pd.read_csv(PATH)
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    return df