
import json
from datetime import datetime


class OfficeDashboard:

    def __init__(self):

        self.office_name = "AI MASTER OFFICE"

        self.agents = {
            "AI Manager": "Ready",
            "Research Agent": "Ready",
            "Script Writer": "Ready",
            "Voice Agent": "Ready",
            "Video Creator": "Ready",
            "Video Editor": "Ready",
            "Publishing Agent": "Ready",
            "Analytics Agent": "Ready"
        }

    def show_dashboard(self):

        print("\n" + "=" * 45)
        print(self.office_name)
        print("=" * 45)

        print("Date:", datetime.now().strftime("%Y-%m-%d"))

        print("\nAGENT STATUS")

        for name, status in self.agents.items():

            print(f"{name}: {status}")

        print("\nTOTAL AGENTS:", len(self.agents))

        print("OFFICE STATUS: INITIALIZED")

        print("=" * 45)

    def export_report(self):

        report = {
            "office": self.office_name,
            "agents": self.agents,
            "total_agents": len(self.agents),
            "status": "initialized"
        }

        with open(
            "office_dashboard.json",
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                report,
                file,
                indent=4
            )

        print("Dashboard report saved!")


if __name__ == "__main__":

    dashboard = OfficeDashboard()

    dashboard.show_dashboard()

    dashboard.export_report()
  
