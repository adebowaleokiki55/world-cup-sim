import numpy as np

def predict_match(team_a, team_b, ratings):
    ra = ratings.get(team_a, 1500)
    rb = ratings.get(team_b, 1500)

    diff = (ra - rb) / 400

    pa = 1 / (1 + np.exp(-diff))
    pb = 1 - pa

    draw = 0.20

    win_a = pa * (1 - draw)
    win_b = pb * (1 - draw)

    return win_a, draw, win_b