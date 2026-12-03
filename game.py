import time
import sys
import shutil
import os
columns, lines = shutil.get_terminal_size()
old_size = (0, 0)

game_running = True
os.system('cls' if os.name == 'nt' else 'clear')
sys.stdout.write("Please wait while the game loads")
sys.stdout.flush()
for i in range(5):
    sys.stdout.write(".")
    sys.stdout.flush()
    time.sleep(0.1)
time.sleep(0.5)
ascii_art = """
╔─────────────────────────────────────────────────────────────────────────────╗
│       _         _              _            _                _ _       _    │
│      / \  _   _| | _____  _ __(_) __ _     / \__      ____ _(_) |_ ___| |   │
│     / _ \| | | | |/ / _ \| '__| |/ _` |   / _ \ \ /\ / / _` | | __/ __| |   │
│    / ___ \ |_| |   < (_) | |  | | (_| |  / ___ \ V  V / (_| | | |_\__ \_|   │
│   /_/   \_\__, |_|\_\___/|_|  |_|\__,_| /_/   \_\_/\_/ \__,_|_|\__|___(_)   │
│           |___/                                                             │
╚─────────────────────────────────────────────────────────────────────────────╝
"""
os.system('cls' if os.name == 'nt' else 'clear')
print(ascii_art)
def specinput(text):
    sys.stdout.write("╔" + (columns - 4) * "─" + "╗\n")
    sys.stdout.write("| " + text + ((columns - (len(text) + 5)) * " ") + "|\n")
    sys.stdout.write("|" + (columns - 34) * " " + "[Press Enter to continue...]" + "  |\n")
    sys.stdout.write("╚" + (columns - 4) * "─" + "╝\n")
    sys.stdout.flush()
    inputtext = sys.stdin.readline().rstrip('\n')
    return input(inputtext)
def game():
    global game_running
    specinput(" [PEASANT] Adventurer! There you are! The Kyng requests you!")
    time.sleep(0.1)
    specinput(" [PEASANT] Perhaps you need a weapon...")
    specinput(" [PEASANT] I hadn't considered you didn't have one.")
    specinput(" [PEASANT] Here, take this simple dagger.")
    specinput(" [YOU] Thank you!")
    print("... Loading Game ...")
    time.sleep(0.5)
    print(" Hint: You can type 'exit' at any time to quit the game.")
    time.sleep(0.5)
    print(" Hint: You can type 'help' at any time to get a list of commands.")
    time.sleep(0.5)
    print(" Hint: You can type 'inventory' at any time to see your inventory.")
    time.sleep(0.5)
    print(" Hint: Go to the castle!")
    specinput(" [PEASANT] Good luck adventurer!")


def main():
    global game_running
    try:
        game()
    except KeyboardInterrupt:
        game_running = False
    os.system('cls' if os.name == 'nt' else 'clear')
    print("\nUntil next time, adventurer!")
if __name__ == "__main__":
    main()