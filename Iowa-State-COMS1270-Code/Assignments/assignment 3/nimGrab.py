# Ceylin Telli                          7-07-2025
# Assignment #3 - NIMGRAB!
#
# This is my version of the classic game NIM, where the goal is to avoid taking the last item.

import random

def print_header():
    print("NIMGRAB!")
    print("By: Ceylin Telli")
    print("[COM S 127 1]\n")

def print_rules():
    print("\n--- Rules of NIMGRAB! ---")
    print("1. The goal is to AVOID taking the last item.")
    print("2. There are 20 to 25 items in a row.")
    print("3. Players take turns removing 1 to 3 items per turn.")
    print("4. You cannot take more items than are left.")
    print("5. The player who takes the LAST item LOSES.")
    print("6. You can play against another human or the computer.\n")

def get_valid_choice(prompt, options):
    while True:
        choice = input(prompt).lower()
        if choice in options:
            return choice

def get_valid_int(prompt, min_val, max_val, items_left):
    while True:
        try:
            num = int(input(prompt))
            if min_val <= num <= max_val and num <= items_left:
                return num
            else:
                print("ERROR: Invalid choice. Please choose again.")
        except:
            print("ERROR: Invalid input. Please enter a number.")

def display_items(n):
    print("Items left:", n)
    print("| " * n)


def player_turn(player, items_left, x, y):
    print(f"{player}'s turn:")
    return get_valid_int(f"How many items do you want to take [{x}-{y}]?: ", x, y, items_left)


def computer_turn(items_left, x, y):
    if items_left == 1:
        return 1
    elif items_left == 2:
        return 1
    elif items_left == 3:
        return 2
    else:
        return random.randint(x, min(y, items_left))


def play_game():
    items = random.randint(20, 25)
    x, y = 1, 3  
    mode = get_valid_choice("Do you want to play against [h]uman or [c]omputer?: ", ["h", "c"])
    
    player1 = "Player 1"
    player2 = "Player 2" if mode == "h" else "Computer"
    turn = 0

    while items > 0:
        display_items(items)
        
        if turn % 2 == 0:
            taken = player_turn(player1, items, x, y)
        else:
            if mode == "h":
                taken = player_turn(player2, items, x, y)
            else:
                taken = computer_turn(items, x, y)
                print(f"Computer takes: {taken}")

        items -= taken

        if items == 0:
            loser = player1 if turn % 2 == 0 else player2
            winner = player2 if turn % 2 == 0 else player1
            print(f"\n{loser} took the last item. {winner} wins!\n")
            break

        turn += 1


def main():
    print_header()
    while True:
        action = get_valid_choice("Do you want to [p]lay, read the [r]ules, or [q]uit?: ", ["p", "r", "q"])
        if action == "p":
            play_game()
        elif action == "r":
            print_rules()
        elif action == "q":
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()
