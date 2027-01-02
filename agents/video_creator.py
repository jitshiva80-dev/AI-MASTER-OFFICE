
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from moviepy.editor import (
    ImageClip,
    AudioFileClip,
    concatenate_videoclips
)
import textwrap


class VideoCreator:

    def __init__(self):
        self.name = "Video Creator Agent"
        self.output_folder = Path("output/videos")
        self.scene_folder = Path("output/scenes")

        self.output_folder.mkdir(parents=True, exist_ok=True)
        self.scene_folder.mkdir(parents=True, exist_ok=True)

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

    def create_scene_images(self, topic="Artificial Intelligence"):

        scenes = [
            "WELCOME TO AI",
            "AI LEARNS FROM DATA",
            "AI CAN RECOGNIZE IMAGES",
            "AI UNDERSTANDS LANGUAGE",
            "AI IS CHANGING OUR WORLD"
        ]

        colors = [
            (20, 35, 80),
            (30, 70, 110),
            (65, 40, 100),
            (20, 90, 100),
            (100, 45, 65)
        ]

        font_path = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
        title_font = ImageFont.truetype(font_path, 65)
        scene_font = ImageFont.truetype(font_path, 48)

        for i, scene in enumerate(scenes):

            image = Image.new(
                "RGB",
                (1080, 1920),
                colors[i]
            )

            draw = ImageDraw.Draw(image)

            draw.rounded_rectangle(
                (70, 350, 1010, 1570),
                radius=55,
                outline=(255, 255, 255),
                width=5
            )

            draw.text(
                (540, 650),
                "AI MASTER OFFICE",
                font=title_font,
                fill="white",
                anchor="mm"
            )

            wrapped_topic = textwrap.wrap(topic, width=20)

            y = 850

            for line in wrapped_topic[:3]:
                draw.text(
                    (540, y),
                    line,
                    font=scene_font,
                    fill=(255, 220, 100),
                    anchor="mm"
                )
                y += 75

            draw.text(
                (540, 1250),
                scene,
                font=scene_font,
                fill="white",
                anchor="mm"
            )

            image_path = self.scene_folder / f"scene_{i + 1}.png"
            image.save(image_path)

            print("Scene created:", image_path)

    def create_video(
        self,
        audio_path,
        output_name="ai_video.mp4",
        topic="Artificial Intelligence"
    ):

        self.create_scene_images(topic)

        audio = AudioFileClip(str(audio_path))
        clips = []
        video = None

        try:
            total = audio.duration
            ratios = [4, 7, 7, 7, 8.46]
            durations = [
                total * r / sum(ratios)
                for r in ratios
            ]

            for i, duration in enumerate(durations, 1):

                image_path = self.scene_folder / f"scene_{i}.png"

                clip = ImageClip(str(image_path)).set_duration(duration)
                clip = clip.resize(
                    lambda t: 1 + 0.06 * (t / duration)
                )
                clip = clip.set_position("center")

                clips.append(clip)

            video = concatenate_videoclips(
                clips,
                method="compose"
            )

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
                
