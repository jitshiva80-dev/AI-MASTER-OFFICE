
from datetime import datetime
from collections import deque


class AgentCommunication:

    def __init__(self):

        self.messages = deque()
        self.history = []

    def send_message(self, sender, receiver, task, data):

        message = {
            "sender": sender,
            "receiver": receiver,
            "task": task,
            "data": data,
            "time": datetime.now().isoformat(),
            "status": "pending"
        }

        self.messages.append(message)

        self.history.append(message)

        print("\nMESSAGE SENT")
        print("From:", sender)
        print("To:", receiver)
        print("Task:", task)

        return message

    def receive_message(self, receiver):

        for message in self.messages:

            if message["receiver"] == receiver:

                self.messages.remove(message)

                message["status"] = "received"

                return message

        return None

    def show_history(self):

        print("\nCOMMUNICATION HISTORY")

        for message in self.history:

            print(
                message["sender"],
                "->",
                message["receiver"],
                "|",
                message["status"]
            )


if __name__ == "__main__":

    office = AgentCommunication()

    office.send_message(
        "Research Agent",
        "Script Writer",
        "Write a video script",
        {"topic": "Artificial Intelligence"}
    )

    received = office.receive_message(
        "Script Writer"
    )

    print("\nRECEIVED MESSAGE:", received)

    office.show_history()
    
