from pathlib import Path
from moviepy.editor import VideoFileClip, AudioFileClip


class VideoEditor:

    def __init__(self):
        self.name = "Video Editor Agent"
        self.output_folder = Path("output/edited")
        self.output_folder.mkdir(parents=True, exist_ok=True)

    def prepare_edit(self, video_path, audio_path, captions):

        video = Path(video_path)
        audio = Path(audio_path)

        if not video.is_file():
            raise FileNotFoundError("Video file not found")

        if not audio.is_file():
            raise FileNotFoundError("Audio file not found")

        return {
            "video": str(video),
            "audio": str(audio),
            "captions": captions,
            "status": "ready_for_editing"
        }

    def edit_video(self, video_path, audio_path, output_name="final_video.mp4"):

        video = VideoFileClip(str(video_path))
        audio = AudioFileClip(str(audio_path))
        final_video = None

        try:
            audio = audio.subclip(0, min(audio.duration, video.duration))
            final_video = video.set_audio(audio)

            output_path = self.output_folder / output_name

            final_video.write_videofile(
                str(output_path),
                fps=24,
                codec="libx264",
                audio_codec="aac",
                preset="ultrafast"
            )

            print("EDITED VIDEO:", output_path)
            return str(output_path)

        finally:
            if final_video:
                final_video.close()
            video.close()
            audio.close()
