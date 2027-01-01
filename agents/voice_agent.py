
from pathlib import Path


class VoiceAgent:

    def __init__(self):
        self.name = "Voice Agent"
        self.output_folder = Path("output/audio")
        self.output_folder.mkdir(
            parents=True,
            exist_ok=True
        )

    def prepare_voice(self, script):

        if not script.strip():
            raise ValueError("Script cannot be empty")

        print("VOICE AGENT")
        print("================")
        print("Script received successfully.")
        print("Voice: English")
        print("Status: Ready for text-to-speech")

        return {
            "script": script,
            "language": "en",
            "output_folder": str(self.output_folder),
            "status": "prepared"
        }


if __name__ == "__main__":

    agent = VoiceAgent()

    sample_script = """
    Welcome to our channel!
    Today we are exploring Artificial Intelligence.
    """

    result = agent.prepare_voice(sample_script)

    print(result)
  
