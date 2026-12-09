def expected_score(rating_a, rating_b):
    esperado = 1/(1 + 10 ** ((rating_b - rating_a) / 400))
    return esperado

def update_ratings(winner, loser, k=32):
    new_winner = round(winner + k * (1 - expected_score(winner, loser)))
    new_loser = round(loser - k * expected_score(loser,winner))
    return new_winner, new_loser
