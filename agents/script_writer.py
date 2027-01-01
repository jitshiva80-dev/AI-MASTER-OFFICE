
class ScriptWriter:

    def __init__(self):
        self.name = "Script Writer Agent"

    def create_script(self, topic):

        script = f"""
VIDEO TOPIC: {topic}

HOOK:
Did you know something surprising about {topic}?

MAIN CONTENT:
Today we are exploring {topic}.
Here are some interesting facts
that you should know.

Keep watching to discover more!

ENDING:
If you enjoyed this video,
follow us for more interesting content.
"""

        return script.strip()


if __name__ == "__main__":

    writer = ScriptWriter()

    result = writer.create_script(
        "Artificial Intelligence"
    )

    print("SCRIPT WRITER AGENT")
    print("===================")
    print(result)
  
