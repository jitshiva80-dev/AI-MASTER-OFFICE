
from pathlib import Path


class VideoEditor:

    def __init__(self):
        self.name = "Video Editor Agent"

        self.output_folder = Path("output/edited")

        self.output_folder.mkdir(
            parents=True,
            exist_ok=True
        )

    def prepare_edit(
        self,
        video_path,
        audio_path,
        captions
    ):

        video = Path(video_path)
        audio = Path(audio_path)

        if not video.is_file():
            raise FileNotFoundError(
                "Video file not found"
            )

        if not audio.is_file():
            raise FileNotFoundError(
                "Audio file not found"
            )

        edit_settings = {
            "video": str(video),
            "audio": str(audio),
            "captions": captions,
            "format": "9:16",
            "resolution": "1080x1920",
            "output_folder": str(
                self.output_folder
            ),
            "status": "ready_for_editing"
        }

        print("VIDEO EDITOR AGENT")
        print("==================")
        print("Video:", video.name)
        print("Audio:", audio.name)
        print("Captions:", captions)
        print("Status: Ready for editing")

        return edit_settings


if __name__ == "__main__":

    editor = VideoEditor()

    print("Video Editor Agent initialized.")
    print("Waiting for video and audio files.")
  
