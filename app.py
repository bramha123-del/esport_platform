from flask import Flask
from ai_engine import PlayerAIEngine
from ml_model import PlayerSkillModel
from rating_engine import CompetitiveRatingEngine
from wallet import Wallet
from player import Player

app = Flask(__name__)

# Engines
ai_engine = PlayerAIEngine()
ml_engine = PlayerSkillModel()
rating_engine = CompetitiveRatingEngine()

# Demo player
player = Player(
    username="ProPlayer",
    rating=1200,
    matches_played=10,
    days_active=30
)

wallet = Wallet(balance=500)


@app.route("/")
def home():
    return """
    <h1>Esports AI Platform</h1>
    <p><a href='/join'>Join Match</a></p>
    """


@app.route("/join")
def join():
    predicted_rank = ml_engine.predict_rank(
        matches=player.matches_played,
        avg_rank=18,
        rating=player.rating,
        earnings=wallet.balance
    )

    rating_change = rating_engine.calculate_rating_change(
        player, int(predicted_rank), "district"
    )

    tier = ai_engine.classify_skill(player.rating, player.matches_played)
    insight = ai_engine.generate_insight(
        player.rating, player.matches_played, wallet.balance
    )
    risk = ai_engine.risk_score(rating_change, player.matches_played)

    player.rating += rating_change
    player.matches_played += 1
    wallet.credit(150, "Match reward")

    return f"""
    <h2>Match Played</h2>
    <p>Predicted Rank: {predicted_rank}</p>
    <p>Rating Change: {rating_change}</p>
    <p>New Rating: {player.rating}</p>
    <p>Wallet Balance: {wallet.balance}</p>
    <p>AI Tier: {tier}</p>
    <p>AI Insight: {insight}</p>
    <p>AI Risk Score: {risk}%</p>
    <br>
    <a href='/join'>Play Again</a>
    """


if __name__ == "__main__":
    print("Starting Esports AI Server...")
    app.run(debug=True)
