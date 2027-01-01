
import unittest

from agents.ai_manager import AIManager
from agents.research_agent import ResearchAgent
from agents.script_writer import ScriptWriter
from agents.voice_agent import VoiceAgent
from agents.video_creator import VideoCreator
from agents.publishing_agent import PublishingAgent
from agents.analytics_agent import AnalyticsAgent


class TestAIMasterOffice(unittest.TestCase):

    def test_manager(self):
        manager = AIManager()
        self.assertEqual(
            manager.name,
            "AI Master Manager"
        )

    def test_research(self):
        agent = ResearchAgent()
        ideas = agent.research(
            "YouTube",
            "Artificial Intelligence"
        )
        self.assertEqual(len(ideas), 5)

    def test_script_writer(self):
        writer = ScriptWriter()
        script = writer.create_script("AI")
        self.assertIn("AI", script)

    def test_voice_agent(self):
        agent = VoiceAgent()
        result = agent.prepare_voice("Hello AI")
        self.assertEqual(result["status"], "prepared")

    def test_video_creator(self):
        agent = VideoCreator()
        result = agent.prepare_video(
            "AI",
            "Welcome to AI"
        )
        self.assertEqual(
            result["status"],
            "ready_for_generation"
        )

    def test_publishing_agent(self):
        agent = PublishingAgent()
        result = agent.prepare_post(
            "YouTube",
            "AI News",
            "Latest AI updates",
            ["AI"]
        )
        self.assertTrue(result["approval_required"])

    def test_analytics_agent(self):
        agent = AnalyticsAgent()
        result = agent.analyze(
            "YouTube", 1000, 100, 20
        )
        self.assertEqual(
            result["engagement_rate"],
            12.0
        )


if __name__ == "__main__":
    unittest.main()
  
