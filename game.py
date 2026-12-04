import time
import sys
import shutil
import os
import math
import threading as t 
import re

"""
The Land of Aykoria, a poor kingdom with a pitiful king, needs your help! Can you save them?

In Aykoria, the peasants remain poor no matter what you try to do to help! After all, you live in Aykoria,
and despite being a knight, the armies are just as poor! A kind peasant hands you a dagger, when you've been summoned by the king.
Most of the people of Aykoria can only dream of meeting the king. But you are getting very lucky today. You've been chosen by the king for your perserverance.
But what were you chosen for? Finding riches, of course! The Kingdom needs money, infrastructure, and most of all, help!

As you walk into the throne room, you notice that something is different. Everything is blindingly shiny, covered in silver and gold! Lustrous sheets of fabric cover the king!
You suppose that's to be expected, and mosey on over to the king. The king gives you directions: West to Willisford, Then North to Nordia.
[number of times the user has died] other knights have been sent and not made it back. As you walk out of the through, you hear a sound.

A giggle.

You turn, and nobody's there. Just the king and the jester, dancing about.

You walk out of the castle, heading to the road to Willisford.

"""
columns, lines = shutil.get_terminal_size()

spellcheckoff = False
ascii_art = rf"""╔{(columns - 3) * "─"}╗
│{math.floor((columns - 71 - 2)/2) * " "}    _         _              _            _                _ _       _ {math.floor((columns - 71 - 2)/2) * " "}│
│{math.floor((columns - 71 - 2)/2) * " "}   / \  _   _| | _____  _ __(_) __ _     / \__      ____ _(_) |_ ___| |{math.floor((columns - 71 - 2)/2) * " "}│
│{math.floor((columns - 71 - 2)/2) * " "}  / _ \| | | | |/ / _ \| '__| |/ _` |   / _ \ \ /\ / / _` | | __/ __| |{math.floor((columns - 71 - 2)/2) * " "}│
│{math.floor((columns - 71 - 2)/2) * " "} / ___ \ |_| |   < (_) | |  | | (_| |  / ___ \ V  V / (_| | | |_\__ \_|{math.floor((columns - 71 - 2)/2) * " "}│
│{math.floor((columns - 71 - 2)/2) * " "}/_/   \_\__, |_|\_\___/|_|  |_|\__,_| /_/   \_\_/\_/ \__,_|_|\__|___(_){math.floor((columns - 71 - 2)/2) * " "}│
│{math.floor((columns - 71 - 2)/2) * " "}        |___/                                                          {math.floor((columns - 71 - 2)/2) * " "}│
╚{(columns - 3) * "─"}╝
"""
try:
    from spellchecker import SpellChecker
    spell = SpellChecker()
except ImportError:
    print("Install pyspellchecker to improve gameplay! [pip install pyspellchecker]")
    testinp = input("Do you really want to play without it? [y/N] ").strip().lower()
    spellcheckoff = testinp == "y"
    sys.exit(0) if testinp != "y" else print("Running without dependency! Expect a potentially hindered experience.")
# requires: pip install pyspellchecker


columns, lines = shutil.get_terminal_size()
old_size = (0, 0)

inventory = {
    "Simple Dagger": 2,
    "Health Potion": 3
}


game_running = True
os.system('cls' if os.name == 'nt' else 'clear')
sys.stdout.write("Please wait while the game loads")
sys.stdout.flush()
for i in range(5):
    sys.stdout.write(".")
    sys.stdout.flush()
    time.sleep(0.1)
time.sleep(0.5)
os.system('cls' if os.name == 'nt' else 'clear')
print(ascii_art)

# Regex pattern to match ANSI escape sequences
ANSI_ESCAPE = re.compile(r'\x1B(?:[@-Z\\-_]|\[[0-?]*[ -/]*[@-~])')

def visible_len(s):
    return len(ANSI_ESCAPE.sub('', s))

def specinput(text):
    os.system('cls' if os.name == 'nt' else 'clear')
    padding = max(0, columns - (visible_len(text) + 5))
    print(ascii_art)
    sys.stdout.write("╔" + (columns - 4) * "─" + "╗\n")
    sys.stdout.write("| " + text + (padding * " ") + "|\n")
    sys.stdout.write("|" + (columns - 34) * " " + "[Press Enter to continue...]" + "  |\n")
    sys.stdout.write("╚" + (columns - 4) * "─" + "╝\n")
    sys.stdout.flush()
    inputtext = sys.stdin.readline().rstrip('\n')
    return inputtext

def startup():
    specinput(" [PEASANT] Adventurer! There you are! The Kyng requests you!")
    time.sleep(0.1)
    specinput(" [PEASANT] Perhaps you need a weapon...")
    specinput(" [PEASANT] I have a \033[3msimple dagger\033[23m [2 dmg] for you.")
    specinput(" [PEASANT] Here, take this \033[3msimple dagger\033[23m [2 dmg].")
    specinput(" [YOU] Thank you!")
    print("... Loading Game ...")
    time.sleep(0.5)
    print(" Hint: You can type 'exit' at any time to quit the game.")
    time.sleep(0.5)
    print(" Hint: You can type 'help' at any time to get a list of commands.")
    time.sleep(0.5)
    print(" Hint: You can type 'inventory' at any time to see your inventory.")
    time.sleep(0.5)
    input(" Hint: Go to the castle!     [Enter to Continue]")
def game():
    global game_running
    startup()
    specinput(" [PEASANT] Good luck adventurer!")
    while game_running:
        print(ascii_art)
        command_loop()
def command_loop():
    global game_running, spellcheckoff, columns, lines, ascii_art
    columns, lines = shutil.get_terminal_size()
    print(ascii_art)
    detectempty = specinput(" Hint: Ready for the next command. ('\033[3mhelp\033[23m' to see commands)").strip()
    if not detectempty:
        return

    words = detectempty.split()
    command = words[0].lower()
    if spellcheckoff:

        # 
        #  NON-SPELL CHECK AREA
        #

        help_command_output = f"""Commands: {(columns - len('Commands: ') - 5) * " "}|
| - help: Show this help message {(columns - len('| - help: Show this help message') - 4) * " "}|
| - inventory \033[3mor\033[23m inv: Show your inventory {(columns - len(' - inventory or inv: Show your inventory') - 5) * " "}|
| - next \033[3mor\033[23m n: move to the next room {(columns - len('| - next or n: move to the next room ') - 3) * " "}|
| - back \033[3mor\033[23m last \033[3mor\033[23m bck: go to the preceeding room{(columns - len('| - back or last or bck: go to the preceeding room') - 3) * " "}|
| - exit: Exit the game{(columns - len('| - exit: Exit the game') - 3) * " "}"""
        if command.lower() == "help":
            specinput(help_command_output)
        elif command.lower() == "inventory" or command.lower() == "inv":
            sys.stdout.write(f"╔" + (columns - 4) * "─" + f"╗\n|   Inventory Contains: {(columns - len('|      Inventory Contains: ')) * ' '}|")
            for item in inventory.items():
                sys.stdout.write(f"\n|     - {item[0]}: {str(item[1]) + (columns - len(f'- {item[0]}: {item[1]}') - 9) * ' '}|")
            sys.stdout.write("\n╚" + (columns - 4) * "─" + "╝\n")
            sys.stdout.flush()
            input()
        elif command.lower() == "exit":
            game_running = False
            return
        elif command.lower() in ("n", "next"):
            pass
        else:
            specinput(" Invalid command. Type 'help' for a list of commands.")
    else:

        #
        # SPELL CHECK AREA
        #
        
        # Only spellcheck if it's not already a valid command or alias
        valid_commands = {"help", "inventory", "inv", "next", "n", "back", "last", "bck", "exit"}
        if command not in valid_commands and spell.unknown([command]):
            corrected = spell.correction(command)
            if corrected:
                command = corrected.lower()
            else:
                command = ""
        if command.lower() == "help":
            specinput(" Commands: \n - help: Show this help message\n - inventory \033[3mor\033[23m inv: Show your inventory\n - next \033[3mor\033[23m n: move to the next room\n - back \033[3mor\033[23m last \033[3mor\033[23m bck: go to the preceeding room\n - exit: Exit the game")
        elif command.lower() == "inventory" or command.lower() == "inv":
            sys.stdout.write(f"╔" + (columns - 4) * "─" + f"╗\n|   Inventory Contains: {(columns - len('|      Inventory Contains: ')) * ' '}|")
            for item in inventory.items():
                sys.stdout.write(f"\n|     - {item[0]}: {str(item[1]) + (columns - len(f'- {item[0]}: {item[1]}') - 9) * ' ' + '|'}")
            sys.stdout.write("\n╚" + (columns - 4) * "─" + "╝\n")
            sys.stdout.flush()
            input()
        elif command.lower() == "exit":
            game_running = False
            return
        elif command.lower() in ("n", "next"):
            pass
        else:
            specinput(" Invalid command. Type 'help' for a list of commands.")
            command_loop()

def main():
    global game_running
    game()

def update_terminal_size():
    global columns, lines, old_columns, old_lines, ascii_art
    old_columns, old_lines = columns, lines
    while game_running:
        columns, lines = shutil.get_terminal_size()
        if (old_columns, old_lines) != (columns, lines):
            ascii_art = rf"""
╔{(columns - 3) * "─"}╗
│{math.floor((columns - 71 - 2)/2) * " "}    _         _              _            _                _ _       _ {math.floor((columns - 71 - 2)/2) * " "}│
│{math.floor((columns - 71 - 2)/2) * " "}   / \  _   _| | _____  _ __(_) __ _     / \__      ____ _(_) |_ ___| |{math.floor((columns - 71 - 2)/2) * " "}│
│{math.floor((columns - 71 - 2)/2) * " "}  / _ \| | | | |/ / _ \| '__| |/ _` |   / _ \ \ /\ / / _` | | __/ __| |{math.floor((columns - 71 - 2)/2) * " "}│
│{math.floor((columns - 71 - 2)/2) * " "} / ___ \ |_| |   < (_) | |  | | (_| |  / ___ \ V  V / (_| | | |_\__ \_|{math.floor((columns - 71 - 2)/2) * " "}│
│{math.floor((columns - 71 - 2)/2) * " "}/_/   \_\__, |_|\_\___/|_|  |_|\__,_| /_/   \_\_/\_/ \__,_|_|\__|___(_){math.floor((columns - 71 - 2)/2) * " "}│
│{math.floor((columns - 71 - 2)/2) * " "}        |___/                                                          {math.floor((columns - 71 - 2)/2) * " "}│
╚{(columns - 3) * "─"}╝
"""
        time.sleep(0.5)
if __name__ == "__main__":
    worker1 = t.Thread(target=main, daemon=True)
    worker2 = t.Thread(target=update_terminal_size, daemon=True)

    worker1.start()
    worker2.start()

    try:
        # 2. Keep the main thread active inside the try block to catch Ctrl+C
        while worker1.is_alive() and worker2.is_alive():
            time.sleep(0.1)
    except KeyboardInterrupt:
        game_running = False
        # 3. Give threads a moment to finish their current loop cleanly
        worker1.join(timeout=1.0)
        worker2.join(timeout=1.0)
        os.system('cls' if os.name == 'nt' else 'clear')
        print("\nUntil next time, adventurer!")