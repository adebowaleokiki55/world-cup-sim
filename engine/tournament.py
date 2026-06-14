import numpy as np
from engine.match import predict_match

def simulate_knockout(teams, ratings):
    teams = teams.copy()
    np.random.shuffle(teams)

    while len(teams) > 1:
        next_round = []

        i = 0
        while i < len(teams):
            t1 = teams[i]

            if i + 1 >= len(teams):
                next_round.append(t1)
                break

            t2 = teams[i + 1]

            p1, _, p2 = predict_match(t1, t2, ratings)

            total = p1 + p2
            if total == 0:
                winner = t1
            else:
                winner = t1 if np.random.rand() < (p1 / total) else t2

            next_round.append(winner)
            i += 2

        teams = next_round

    return teams[0]