
import json
from pathlib import Path
from datetime import datetime


class TaskScheduler:

    def __init__(self):

        self.file = Path("output/tasks.json")
        self.file.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        if self.file.exists():
            self.tasks = json.loads(
                self.file.read_text(encoding="utf-8")
            )
        else:
            self.tasks = []

    def save(self):

        self.file.write_text(
            json.dumps(
                self.tasks,
                indent=4,
                ensure_ascii=False
            ),
            encoding="utf-8"
        )

    def add_task(self, agent, description):

        task = {
            "id": len(self.tasks) + 1,
            "agent": agent,
            "description": description,
            "created_at": datetime.now().isoformat(),
            "status": "pending"
        }

        self.tasks.append(task)
        self.save()

        print("New task added:", description)

        return task

    def complete_task(self, task_id):

        for task in self.tasks:

            if task["id"] == task_id:

                task["status"] = "completed"
                self.save()

                return True

        return False

    def show_tasks(self):

        print("\nAI OFFICE TASK LIST")

        for task in self.tasks:

            print(
                task["id"],
                task["agent"],
                task["description"],
                task["status"]
            )


if __name__ == "__main__":

    scheduler = TaskScheduler()

    scheduler.add_task(
        "Research Agent",
        "Research AI video topics"
    )

    scheduler.show_tasks()
  
