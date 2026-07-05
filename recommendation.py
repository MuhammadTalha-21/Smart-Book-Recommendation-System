import pandas as pd

class RecommendationEngine:

    def __init__(self, dataset):
        self.data = pd.read_csv(dataset)

    def recommend(self, interest):

        interest = interest.lower()
        scores = []

        for _, row in self.data.iterrows():

            tags = row["Tags"].lower().split(",")

            score = 0

            for tag in tags:
                if tag.strip() in interest:
                    score += 1

            scores.append(score)

        self.data["Score"] = scores

        result = self.data.sort_values(
            by="Score",
            ascending=False
        )

        result = result[result["Score"] > 0]

        return result.head(5)