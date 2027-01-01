
from agents.research_agent import ResearchAgent
from agents.script_writer import ScriptWriter
from agents.voice_agent import VoiceAgent
from agents.video_creator import VideoCreator
from agents.publishing_agent import PublishingAgent


class FullWorkflow:

    def __init__(self):
        self.research = ResearchAgent()
        self.writer = ScriptWriter()
        self.voice = VoiceAgent()
        self.video = VideoCreator()
        self.publisher = PublishingAgent()

    def run(self, platform, topic):

        print("\nAI MASTER OFFICE WORKFLOW")
        print("=========================")

        # Step 1: Research
        ideas = self.research.research(platform, topic)
        print("\nRESEARCH COMPLETED")

        if not ideas:
            print("No ideas found.")
            return

        selected_topic = ideas[0]
        print("Selected:", selected_topic)

        # Step 2: Script
        script = self.writer.create_script(selected_topic)
        print("\nSCRIPT COMPLETED")
        print(script)

        # Step 3: Voice preparation
        voice_result = self.voice.prepare_voice(script)
        print("\nVOICE STATUS")
        print(voice_result)

        # Step 4: Video preparation
        video_result = self.video.prepare_video(
            selected_topic,
            script
        )
        print("\nVIDEO STATUS")
        print(video_result)

        # Step 5: Publishing draft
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
            "voice": voice_result,
            "video": video_result,
            "post": post
        }


if __name__ == "__main__":

    office = FullWorkflow()

    office.run(
        "YouTube",
        "Artificial Intelligence"
    )
  
