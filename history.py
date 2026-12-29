
import os

HISTORY_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "history.txt")


def add_history(calculation):
    with open(HISTORY_FILE, "a", encoding="utf-8") as file:
        file.write(calculation + "\n")


def show_history():
    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as file:
            content = file.read()

        if content:
            print("\n----- CALCULATION HISTORY -----")
            print(content)
        else:
            print("No calculation history yet!")

    except FileNotFoundError:
        print("No calculation history yet!")

    print("History file:", HISTORY_FILE)
    os.startfile(HISTORY_FILE) 