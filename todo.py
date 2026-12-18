import json
from pathlib import Path
FILE = Path(__file__).with_name("tasks.json")
def load():
    return json.loads(FILE.read_text()) if FILE.exists() else []
def save(tasks):
    FILE.write_text(json.dumps(tasks, indent=2))
def main():
    tasks = load()
    while True:
        print("\n1 Add  2 List  3 Complete  4 Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            title = input("Task: ").strip()
            if title: tasks.append({"title": title, "done": False}); save(tasks)
        elif choice == "2":
            for i, task in enumerate(tasks, 1):
                print(f"{i}. [{'x' if task['done'] else ' '}] {task['title']}")
        elif choice == "3":
            try:
                i = int(input("Task number: ")) - 1
                tasks[i]["done"] = True; save(tasks)
            except (ValueError, IndexError): print("Invalid task number")
        elif choice == "4": break
        else: print("Choose 1-4")
if __name__ == "__main__": main()
