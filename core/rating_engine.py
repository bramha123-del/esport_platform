class CompetitiveRatingEngine:
    LEVEL_WEIGHT = {
        "daily": 1.0,
        "district": 1.5,
        "state": 2.0,
        "national": 3.0,
        "international": 4.0
    }

    def calculate_rating_change(self, player, rank, lobby_level):
        level_factor = self.LEVEL_WEIGHT[lobby_level]

        consistency_factor = min(
            player.matches_played / max(player.days_active, 1),
            1.5
        )

        base_change = (50 - rank)
        rating_delta = base_change * level_factor * consistency_factor

        return round(rating_delta, 2)
