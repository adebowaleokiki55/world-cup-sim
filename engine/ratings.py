START = 1500
K = 20

def build_ratings(results):
    ratings = {}

    def get(team):
        return ratings.get(team, START)

    def expected(a, b):
        return 1 / (1 + 10 ** ((b - a) / 400))

    for _, r in results.iterrows():
        home = r["home_team"]
        away = r["away_team"]

        hs = r["home_score"]
        as_ = r["away_score"]

        ra = get(home)
        rb = get(away)

        exp = expected(ra, rb)

        if hs > as_:
            sa, sb = 1, 0
        elif hs < as_:
            sa, sb = 0, 1
        else:
            sa, sb = 0.5, 0.5

        ratings[home] = ra + K * (sa - exp)
        ratings[away] = rb + K * (sb - (1 - exp))

    return ratings