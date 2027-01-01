
from agents.research_agent import ResearchAgent
from agents.script_writer import ScriptWriter
from agents.voice_agent import VoiceAgent
from agents.video_creator import VideoCreator
from agents.video_editor import VideoEditor
from agents.publishing_agent import PublishingAgent


class FullWorkflow:

    def __init__(self):
        self.research = ResearchAgent()
        self.writer = ScriptWriter()
        self.voice = VoiceAgent()
        self.video = VideoCreator()
        self.editor = VideoEditor()
        self.publisher = PublishingAgent()

    def run(self, platform, topic):

        print("\nAI MASTER OFFICE WORKFLOW")
        print("=========================")

        # Step 1: Research
        ideas = self.research.research(platform, topic)

        if not ideas:
            print("No ideas found.")
            return

        selected_topic = ideas[0]
        print("Selected:", selected_topic)

        # Step 2: Script
        script = self.writer.create_script(selected_topic)
        print("\nSCRIPT COMPLETED")

        # Step 3: Voice
        voice_path = self.voice.prepare_voice(script)
        print("VOICE:", voice_path)

        # Step 4: Video creation
        video_settings = self.video.prepare_video(
            selected_topic, script
        )

        video_path = self.video.create_video(
            audio_path=voice_path,
            output_name="workflow_video.mp4"
        )
        print("VIDEO CREATED:", video_path)

        # Step 5: Video editing
        edited_path = self.editor.edit_video(
            video_path=video_path,
            audio_path=voice_path,
            output_name="workflow_edited.mp4"
        )
        print("VIDEO EDITED:", edited_path)

        # Step 6: Publishing draft
        post = self.publisher.prepare_post(
            platform,
            selected_topic,
            script,
            ["AI", "Technology", "Education"]
        )

        print("\nPUBLISHING DRAFT")
        print(post)

        print("\nWORKFLOW COMPLETED")
        print("Human approval required before publishing.")

        return {
            "topic": selected_topic,
            "script": script,
            "voice": voice_path,
            "video": video_path,
            "edited_video": edited_path,
            "post": post
        }


if __name__ == "__main__":

    office = FullWorkflow()

    office.run(
        "YouTube",
        "Artificial Intelligence"
    )
    
