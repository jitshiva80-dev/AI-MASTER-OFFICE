
import json
from pathlib import Path
from datetime import datetime


class PublishingAgent:

    def __init__(self):
        self.name = "Publishing Agent"

        self.output_folder = Path("output/publishing")
        self.output_folder.mkdir(
            parents=True,
            exist_ok=True
        )

    def prepare_post(
        self,
        platform,
        title,
        description,
        hashtags
    ):

        allowed_platforms = [
            "Instagram",
            "Facebook",
            "YouTube"
        ]

        if platform not in allowed_platforms:
            raise ValueError("Unsupported platform")

        post = {
            "platform": platform,
            "title": title,
            "description": description,
            "hashtags": hashtags,
            "created_at": datetime.now().isoformat(),
            "approval_required": True,
            "status": "waiting_for_approval"
        }

        filename = (
            platform.lower() + "_post.json"
        )

        filepath = self.output_folder / filename

        with open(filepath, "w", encoding="utf-8") as file:
            json.dump(
                post,
                file,
                indent=4,
                ensure_ascii=False
            )

        print("PUBLISHING AGENT")
        print("================")
        print("Platform:", platform)
        print("Status: Waiting for approval")

        return post


if __name__ == "__main__":

    agent = PublishingAgent()

    agent.prepare_post(
        "YouTube",
        "Amazing AI Facts",
        "Discover interesting facts about AI.",
        ["AI", "Technology", "Shorts"]
    )
  
