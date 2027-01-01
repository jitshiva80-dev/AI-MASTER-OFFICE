
import json
from pathlib import Path
from datetime import datetime


class AIMemory:

    def __init__(self):

        self.memory_file = Path(
            "output/office_memory.json"
        )

        self.memory_file.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        if self.memory_file.exists():

            self.memories = json.loads(
                self.memory_file.read_text(
                    encoding="utf-8"
                )
            )

        else:
            self.memories = []

    def save_memory(self, category, content):

        memory = {
            "id": len(self.memories) + 1,
            "category": category,
            "content": content,
            "created_at": datetime.now().isoformat()
        }

        self.memories.append(memory)

        self.memory_file.write_text(
            json.dumps(
                self.memories,
                indent=4,
                ensure_ascii=False
            ),
            encoding="utf-8"
        )

        print("Memory saved successfully!")

        return memory

    def search_memory(self, keyword):

        results = []

        for memory in self.memories:

            if keyword.lower() in str(
                memory["content"]
            ).lower():

                results.append(memory)

        return results

    def show_all_memories(self):

        for memory in self.memories:

            print(
                memory["id"],
                memory["category"],
                memory["content"]
            )


if __name__ == "__main__":

    memory = AIMemory()

    memory.save_memory(
        "Research",
        "Artificial Intelligence video research"
    )

    print("\nMEMORY SEARCH")

    results = memory.search_memory("Artificial")

    for result in results:
        print(result)
      
