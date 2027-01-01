
from pathlib import Path
from moviepy.editor import ImageClip, AudioFileClip, concatenate_videoclips


class VideoCreator:

    def __init__(self):
        self.name = "Video Creator Agent"
        self.output_folder = Path("output/videos")
        self.scene_folder = Path("output/scenes")
        self.output_folder.mkdir(parents=True, exist_ok=True)

    def prepare_video(self, topic, script):
        if not topic.strip():
            raise ValueError("Topic cannot be empty")
        if not script.strip():
            raise ValueError("Script cannot be empty")

        return {
            "topic": topic,
            "script": script,
            "format": "9:16",
            "resolution": "1080x1920",
            "status": "ready_for_generation"
        }

    def create_video(self, audio_path, output_name="ai_video.mp4"):

        audio = AudioFileClip(str(audio_path))
        clips = []
        video = None

        try:
            total = audio.duration
            ratios = [4, 7, 7, 7, 8.46]
            durations = [total * r / 33.46 for r in ratios]

            for i, duration in enumerate(durations, 1):
                image_path = self.scene_folder / f"scene_{i}.png"

                if not image_path.exists():
                    raise FileNotFoundError(image_path)

                clip = ImageClip(str(image_path)).set_duration(duration)
                clip = clip.resize(lambda t: 1 + 0.06 * (t / duration))
                clip = clip.set_position("center")
                clips.append(clip)

            video = concatenate_videoclips(clips, method="compose")
            video = video.set_audio(audio)

            output_path = self.output_folder / output_name

            video.write_videofile(
                str(output_path),
                fps=24,
                codec="libx264",
                audio_codec="aac",
                preset="ultrafast"
            )

            print("VIDEO CREATED:", output_path)
            return str(output_path)

        finally:
            if video is not None:
                video.close()
            audio.close()
            for clip in clips:
                clip.close()
                
