
from pathlib import Path


class VideoCreator:

    def __init__(self):
        self.name = "Video Creator Agent"
        self.output_folder = Path("output/videos")

        self.output_folder.mkdir(
            parents=True,
            exist_ok=True
        )

    def prepare_video(self, topic, script):

        if not topic.strip():
            raise ValueError("Topic cannot be empty")

        if not script.strip():
            raise ValueError("Script cannot be empty")

        video_settings = {
            "topic": topic,
            "script": script,
            "format": "9:16",
            "resolution": "1080x1920",
            "duration": "40 seconds",
            "output_folder": str(self.output_folder),
            "status": "ready_for_generation"
        }

        print("VIDEO CREATOR AGENT")
        print("===================")
        print("Topic:", topic)
        print("Format: 9:16")
        print("Duration: 40 seconds")
        print("Status: Ready for generation")

        return video_settings


if __name__ == "__main__":

    creator = VideoCreator()

    result = creator.prepare_video(
        "Artificial Intelligence",
        "Welcome to our AI channel!"
    )

    print(result)
  
