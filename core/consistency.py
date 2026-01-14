import statistics

def consistency_score(rank_history):
    if len(rank_history) < 5:
        return 0.4

    variance = statistics.variance(rank_history)
    score = 1 / (1 + variance)

    return round(score, 3)
