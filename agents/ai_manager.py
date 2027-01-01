
class AIManager:
    def __init__(self):
        self.name = "AI Master Manager"
        self.agents = [
            "Research Agent",
            "Script Writer",
            "Voice Agent",
            "Video Creator",
            "Publishing Agent",
            "Analytics Agent"
        ]

    def show_office(self):
        print("AI MASTER OFFICE")
        print("================")

        for agent in self.agents:
            print(f"[READY] {agent}")

    def assign_task(self, task):
        print("\nManager received a new task:")
        print(task)
        print("\nTask status: Waiting for assignment")

    def start(self):
        self.show_office()
        self.assign_task(
            "Prepare social media content"
        )


if __name__ == "__main__":
    manager = AIManager()
    manager.start()
  
