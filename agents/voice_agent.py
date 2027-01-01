
from pathlib import Path
import asyncio
import edge_tts


class VoiceAgent:

    def __init__(self):
        self.name = "Voice Agent"
        self.output_folder = Path("output/audio")
        self.output_folder.mkdir(
            parents=True,
            exist_ok=True
        )
        self.voice = "hi-IN-MadhurNeural"

    async def create_audio(self, script, filename="hindi_voice.mp3"):

        if not script.strip():
            raise ValueError("Script cannot be empty")

        output_path = self.output_folder / filename

        communicate = edge_tts.Communicate(
            script,
            self.voice
        )

        await communicate.save(str(output_path))

        print("Hindi Voice Created!")
        print("Saved:", output_path)

        return str(output_path)

    def prepare_voice(self, script):

        if not script.strip():
            raise ValueError("Script cannot be empty")

        return asyncio.run(
            self.create_audio(script)
        )


if __name__ == "__main__":

    agent = VoiceAgent()

    sample_script = """
    नमस्कार दोस्तों!
    आज हम Artificial Intelligence के बारे में जानेंगे।
    """

    result = asyncio.run(
        agent.create_audio(sample_script)
    )

    print(result)
    
