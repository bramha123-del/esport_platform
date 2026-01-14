def eligible_for_next_level(player_rating, current_level):
    thresholds = {
        "daily": 1100,
        "district": 1300,
        "state": 1500,
        "national": 1700
    }

    if current_level not in thresholds:
        return False

    return player_rating >= thresholds[current_level]
