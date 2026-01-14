class PlayerAIEngine:
    def __init__(self):
        pass

    # ---------- AI SKILL TIER ----------
    def classify_skill(self, rating, matches):
        if rating < 1000 or matches < 5:
            return "Beginner"
        elif rating < 1400:
            return "Semi-Pro"
        elif rating < 1800:
            return "Pro"
        else:
            return "Elite"

    # ---------- AI INSIGHT GENERATOR ----------
    def generate_insight(self, rating, matches, earnings):
        if matches < 5:
            return "Not enough data. Encourage more matches."

        earnings_per_match = earnings / max(matches, 1)

        if rating > 1600 and earnings_per_match < 50:
            return "High skill but low earnings. Suggest higher-level tournaments."

        if rating < 1200 and earnings_per_match > 200:
            return "Possible lobby farming detected. Monitor performance."

        if rating > 1500 and matches > 30:
            return "Consistent high performance. Eligible for national-level events."

        return "Stable progression. Continue current play style."

    # ---------- AI RISK DETECTION ----------
    def risk_score(self, rating_change, matches):
        risk = 0

        if rating_change > 120:
            risk += 40

        if matches < 10 and rating_change > 80:
            risk += 30

        if rating_change < 0:
            risk -= 10

        return min(max(risk, 0), 100)
