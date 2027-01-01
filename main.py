
from agents.ai_manager import AIManager
from agents.research_agent import ResearchAgent
from agents.script_writer import ScriptWriter
from agents.voice_agent import VoiceAgent
from agents.video_creator import VideoCreator
from agents.video_editor import VideoEditor
from agents.publishing_agent import PublishingAgent
from agents.analytics_agent import AnalyticsAgent


class AIMasterOffice:

    def __init__(self):

        print("Starting AI MASTER OFFICE...")

        self.manager = AIManager()
        self.research = ResearchAgent()
        self.writer = ScriptWriter()
        self.voice = VoiceAgent()
        self.video = VideoCreator()
        self.editor = VideoEditor()
        self.publisher = PublishingAgent()
        self.analytics = AnalyticsAgent()

        print("All agents initialized!")

    def dashboard(self):

        print("\n" + "=" * 40)
        print("       AI MASTER OFFICE")
        print("=" * 40)

        departments = [
            "AI Manager",
            "Research Department",
            "Script Writing Department",
            "Voice Department",
            "Video Creation Department",
            "Video Editing Department",
            "Publishing Department",
            "Analytics Department"
        ]

        for department in departments:
            print("[READY] " + department)

        print("=" * 40)
        print("Office initialization completed.")


if __name__ == "__main__":

    office = AIMasterOffice()
    office.dashboard()
  
