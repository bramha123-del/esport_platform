import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split


class PlayerSkillModel:
    def __init__(self):
        self.model = LinearRegression()
        self.trained = False

    def generate_training_data(self, n=500):
        np.random.seed(42)

        matches = np.random.randint(5, 200, n)
        avg_rank = np.random.uniform(1, 50, n)
        rating = np.random.uniform(800, 2500, n)
        earnings = np.random.uniform(0, 200000, n)

        expected_rank = (
            0.4 * avg_rank
            - 0.0005 * rating
            - 0.00001 * earnings
            + np.random.normal(0, 3, n)
        )

        data = pd.DataFrame({
            "matches": matches,
            "avg_rank": avg_rank,
            "rating": rating,
            "earnings": earnings,
            "expected_rank": expected_rank
        })

        return data

    def train(self):
        data = self.generate_training_data()

        X = data[["matches", "avg_rank", "rating", "earnings"]]
        y = data["expected_rank"]

        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2
        )

        self.model.fit(X_train, y_train)
        self.trained = True

    def predict_rank(self, matches, avg_rank, rating, earnings):
        if not self.trained:
            self.train()

        X = np.array([[matches, avg_rank, rating, earnings]])
        prediction = self.model.predict(X)[0]

        return max(1, round(prediction, 2))
