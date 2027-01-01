
class ResearchAgent:

    def __init__(self):
        self.name = "Research Agent"

    def research(self, platform, topic):

        print("\nRESEARCH AGENT")
        print("================")

        print("Platform:", platform)
        print("Topic:", topic)

        ideas = [
            f"Top 5 facts about {topic}",
            f"Unknown secrets of {topic}",
            f"Things people don't know about {topic}",
            f"Latest developments in {topic}",
            f"Interesting story about {topic}"
        ]

        print("\nCONTENT IDEAS")

        for number, idea in enumerate(ideas, 1):
            print(f"{number}. {idea}")

        return ideas


if __name__ == "__main__":

    agent = ResearchAgent()

    agent.research(
        "YouTube",
        "Artificial Intelligence"
    )
