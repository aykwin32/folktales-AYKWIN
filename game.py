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
    sys.stdout.write("| " + text + ((columns - (len(text) + 4)) * " ") + "|\n")
    sys.stdout.write("|" + (columns - 34) * " " + "[Press Enter to continue...]" + "  |\n")
    sys.stdout.write("╚" + (columns - 4) * "─" + "╝\n")
    sys.stdout.flush()
    inputtext = sys.stdin.readline().rstrip('\n')
    return input(inputtext)
def game():
    global game_running
    specinput("Adventurer! There you are! The Kyng requests you!")
    time.sleep(0.1)
    specinput("Perhaps you need a weapon...")
    specinput("I hadn't considered you didn't have one.")
    specinput("Here, take this simple dagger.")
def main():
    global game_running
    while game_running:
        try:
            game()
        except KeyboardInterrupt:
            game_running = False
            break
    os.system('cls' if os.name == 'nt' else 'clear')
    print("\nUntil next time, adventurer!")
if __name__ == "__main__":
    main()