
import json
from pathlib import Path


class AnalyticsAgent:

    def __init__(self):

        self.name = "Analytics Agent"

        self.output_folder = Path("output/reports")

        self.output_folder.mkdir(
            parents=True,
            exist_ok=True
        )

    def analyze(self, platform, views, likes, comments):

        if min(views, likes, comments) < 0:
            raise ValueError("Metrics cannot be negative")

        engagement_rate = 0

        if views > 0:
            engagement_rate = (
                (likes + comments) / views
            ) * 100

        report = {

            "platform": platform,
            "views": views,
            "likes": likes,
            "comments": comments,

            "engagement_rate": round(
                engagement_rate, 2
            ),

            "status": "analysis_completed"

        }

        filename = (
            platform.lower() + "_report.json"
        )

        filepath = self.output_folder / filename

        with open(filepath, "w", encoding="utf-8") as file:

            json.dump(
                report,
                file,
                indent=4
            )

        print("ANALYTICS AGENT")
        print("================")

        for key, value in report.items():
            print(f"{key}: {value}")

        return report


if __name__ == "__main__":

    agent = AnalyticsAgent()

    agent.analyze(
        "YouTube",
        10000,
        800,
        120
    )
  
