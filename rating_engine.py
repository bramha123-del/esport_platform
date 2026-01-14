class CompetitiveRatingEngine:
    def calculate_rating_change(self, player, rank, level):
        level_weight = {
            "daily": 1,
            "district": 1.5,
            "national": 2,
            "international": 3
        }

        base = max(1, 50 - rank)
        consistency = min(player.matches_played / 20, 1.5)

        return round(base * level_weight[level] * consistency, 2)
