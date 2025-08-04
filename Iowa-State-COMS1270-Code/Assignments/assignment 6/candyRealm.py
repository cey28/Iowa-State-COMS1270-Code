# Ceylin Telli             8-2-2025
# COM S 127 Section 1 - Assignment #6
#
# This is my version of the classic board game 'Candy Land', called 'Candy Realm!'
# This program allows 1 to 4 players (humans and/or AI) to take turns drawing cards
# and moving across a colorful board. The goal is to be the first player to reach
# the last 4 positions. Players can draw color cards or special power cards like
# JUMP, SWAP, and BOOST. The game includes visual feedback, turn-based play, and
# user-friendly interaction from a main menu.


import random
import sys


try:
    from colorama import init, Fore, Back, Style
    init(autoreset=True)
    colors_work = True
except:
    colors_work = False

class CandyGame:
    def __init__(self):
        """Initialize the game with basic settings"""
        self.colors = ['M', 'R', 'B', 'Y', 'C', 'G']  
        self.color_names = {
            'M': 'Magenta', 'R': 'Red', 'B': 'Blue', 
            'Y': 'Yellow', 'C': 'Cyan', 'G': 'Green'
        }

        self.power_cards = ['JUMP', 'SWAP', 'BOOST']
        self.power_card_names = {
            'JUMP': 'Jump Forward',
            'SWAP': 'Position Swap', 
            'BOOST': 'Double Move'
        }
        self.reset_game()
        
    def reset_game(self):
        """Reset all game data for a new game"""
        self.players = []  
        self.current_player = 0  
        self.deck = []  
        self.board = []  
        self.player_positions = [0, 0, 0, 0]  
        self.game_over = False  
        self.winner = None  
        
    def create_board(self):
        """Create the game board with colored spaces"""
        board_colors = []
        for i in range(18):  
            color = random.choice(self.colors)
            board_colors.append(color)
        self.board = ['START'] + board_colors + ['GOAL!']
        
    def create_deck(self, copies_per_card):
        """Create the deck with specified number of copies of each card"""
        self.deck = []  

        for i in range(copies_per_card):
            for color in self.colors:
                self.deck.append(color)
        
        
        for power_card in self.power_cards:
            self.deck.append(power_card)
            
        random.shuffle(self.deck)  
        
    def get_color_display(self, color):
        """Return colored text if colorama is available"""
        if not colors_work:
            return color
            
        color_map = {
            
            'M': Fore.LIGHTMAGENTA_EX + Back.BLACK + Style.BRIGHT,
            'R': Fore.LIGHTRED_EX + Back.BLACK + Style.BRIGHT,
            'B': Fore.LIGHTBLUE_EX + Back.BLACK + Style.BRIGHT,
            'Y': Fore.LIGHTYELLOW_EX + Back.BLACK + Style.BRIGHT,
            'C': Fore.LIGHTCYAN_EX + Back.BLACK + Style.BRIGHT,
            'G': Fore.LIGHTGREEN_EX + Back.BLACK + Style.BRIGHT,
            
            'JUMP': Fore.BLACK + Back.LIGHTGREEN_EX + Style.BRIGHT,
            'SWAP': Fore.BLACK + Back.LIGHTMAGENTA_EX + Style.BRIGHT,
            'BOOST': Fore.BLACK + Back.LIGHTYELLOW_EX + Style.BRIGHT
        }
        
        if color in color_map:
            return f"{color_map[color]}{color}{Style.RESET_ALL}"
        return color
        
    def get_visual_width(self, text):
        """Figure out how long text really is without color codes"""
        import re
        ansi_pattern = re.compile(r'\x1B(?:[@-Z\\-_]|\[[0-?]*[ -/]*[@-~])')
        clean_text = ansi_pattern.sub('', text)
        return len(clean_text)
        
    def display_board(self):
        """Display the current state of the board with player positions"""
        print()
        
        
        board_spaces = []
        for space in self.board:
            if space in ['START', 'GOAL!']:
                board_spaces.append(f"{space} ")
            else:
                board_spaces.append(f"{self.get_color_display(space)} ")
        
        
        player_line = ""
        for i in range(len(self.board)):
            space_width = self.get_visual_width(board_spaces[i])
            players_here = []
            for p_idx, pos in enumerate(self.player_positions):
                if pos == i:
                    players_here.append(str(p_idx + 1))
            
            if players_here:
                player_text = " ".join(players_here)
                
                padding_needed = space_width - len(player_text)
                left_pad = padding_needed // 2
                right_pad = padding_needed - left_pad
                player_line += " " * left_pad + player_text + " " * right_pad
            else:
                player_line += " " * space_width
        print(player_line)
        
        
        board_line = "".join(board_spaces)
        print(board_line)
        
       
        if self.deck:
            deck_display = "CARDS "
            for card in self.deck:
                deck_display += f"{self.get_color_display(card)} "
            print(deck_display)
        else:
            print("CARDS [EMPTY]")
        print()
        
    def get_user_input(self, question, input_type=str, valid_choices=None):
        """Get input from user with basic error checking"""
        while True:
            try:
                user_answer = input(question).strip()
                
                if input_type == int:
                    number = int(user_answer)
                    if valid_choices and number not in valid_choices:
                        print(f"Please enter a number between {min(valid_choices)} and {max(valid_choices)}.")
                        continue
                    return number
                elif input_type == str:
                    if valid_choices and user_answer.lower() not in valid_choices:
                        print(f"Please enter one of: {', '.join(valid_choices)}")
                        continue
                    return user_answer.lower()
                else:
                    return user_answer
                    
            except ValueError:
                if input_type == int:
                    print("Please enter a valid number.")
                else:
                    print("Invalid input. Please try again.")
            except KeyboardInterrupt:
                print("\nGame interrupted. Going back to main menu...")
                return None
                
    def setup_players(self):
        """Setup players for the game"""
        num_humans = self.get_user_input("How Many Human Players [1] - [4]?: ", int, range(1, 5))
        if num_humans is None:
            return False
            
        self.players = []
        
        
        for i in range(num_humans):
            while True:
                if colors_work:
                    name = input(f"{Fore.LIGHTGREEN_EX + Style.BRIGHT}Enter name for Player {i + 1}: {Style.RESET_ALL}").strip()
                else:
                    name = input(f"Enter name for Player {i + 1}: ").strip()
                
                if name:  
                    
                    if len(name) > 15:
                        print("Name too long! Please use 15 characters or less.")
                        continue
                    self.players.append({'type': 'HUMAN', 'name': name})
                    break
                else:
                    print("Name cannot be empty! Please enter a valid name.")
            
        
        ai_names = ['Candy Bot', 'Sweet AI', 'Sugar Genius', 'Gummy Master'] 
        for i in range(4 - num_humans):
            self.players.append({'type': 'COMPUTER', 'name': ai_names[i]})
            
        return True
        
    def setup_deck(self):
        """Setup the deck with user-specified copies"""
        copies = self.get_user_input("How Many Copies Of Each Card [1] - [5]?: ", int, range(1, 6))
        if copies is None:
            return False
        self.create_deck(copies)
        return True
        
    def draw_card(self):
        """Take the top card from the deck"""
        if not self.deck:  
            
            self.create_deck(3)  
            print("Deck was empty! Made a new deck with 3 copies of each card + power cards.")
        return self.deck.pop(0)  
        
    def shuffle_deck(self):
        """Mix up all the cards in the deck"""
        random.shuffle(self.deck)
        
    def find_next_position(self, current_pos, color):
        """Find where to move next based on the color card"""
        
        for i in range(current_pos + 1, len(self.board)):
            if self.board[i] == color:
                return i
        
       
        return len(self.board) - 1  
        
    def move_player(self, player_idx, color):
        """Move a player when they draw a color card"""
        current_pos = self.player_positions[player_idx]
        new_pos = self.find_next_position(current_pos, color)
        spaces_moved = new_pos - current_pos
        
        self.player_positions[player_idx] = new_pos
        
        
        if new_pos >= len(self.board) - 4:
            self.game_over = True
            self.winner = player_idx
            
        return spaces_moved
        
    def handle_power_card(self, player_idx, power_card):
        """Do the special power card effects"""
        player = self.players[player_idx]
        current_pos = self.player_positions[player_idx]
        
        if power_card == 'JUMP':
            
            jump_distance = random.randint(3, 5)  
            new_pos = min(current_pos + jump_distance, len(self.board) - 1)
            self.player_positions[player_idx] = new_pos
            spaces_moved = new_pos - current_pos
            if colors_work:
                print(f"{Fore.GREEN + Style.BRIGHT}JUMP POWER! {player['name']} jumps forward {spaces_moved} spaces!{Style.RESET_ALL}")
            else:
                print(f"JUMP POWER! {player['name']} jumps forward {spaces_moved} spaces!")
            
            
            if new_pos >= len(self.board) - 4:
                self.game_over = True
                self.winner = player_idx
            return spaces_moved
            
        elif power_card == 'SWAP':
            
            other_players = [(i, pos) for i, pos in enumerate(self.player_positions) 
                           if i != player_idx and i < len(self.players)]
            if other_players:
                
                target_player, target_pos = max(other_players, key=lambda x: x[1])
                
                
                self.player_positions[player_idx] = target_pos
                self.player_positions[target_player] = current_pos
                
                target_name = self.players[target_player]['name']
                if colors_work:
                    print(f"{Fore.MAGENTA + Style.BRIGHT}SWAP POWER! {player['name']} swaps positions with {target_name}!{Style.RESET_ALL}")
                else:
                    print(f"SWAP POWER! {player['name']} swaps positions with {target_name}!")
                
                
                if target_pos >= len(self.board) - 4:
                    self.game_over = True
                    self.winner = player_idx
                return target_pos - current_pos
            else:
                if colors_work:
                    print(f"{Fore.MAGENTA + Style.BRIGHT}SWAP POWER! No other players to swap with!{Style.RESET_ALL}")
                else:
                    print(f"SWAP POWER! No other players to swap with!")
                return 0
                
        elif power_card == 'BOOST':
           
            if colors_work:
                print(f"{Fore.YELLOW + Style.BRIGHT}BOOST POWER! {player['name']}'s gets bonus movement!{Style.RESET_ALL}")
            else:
                print(f"BOOST POWER! {player['name']}'s gets bonus movement!")
            
            new_pos = min(current_pos + 2, len(self.board) - 1)
            self.player_positions[player_idx] = new_pos
            spaces_moved = new_pos - current_pos
            
            
            if new_pos >= len(self.board) - 4:
                self.game_over = True
                self.winner = player_idx
            return spaces_moved
            
        return 0
        
    def ai_turn(self, player_idx):
        """Handle AI player turn"""
        player = self.players[player_idx]
        
        
        if random.random() < 0.8 and self.deck:  
            
            card = self.draw_card()
            if card in self.power_cards:
               
                spaces_moved = self.handle_power_card(player_idx, card)
                print(f"{player['name']} ({player['type']}) has drawn: {self.get_color_display(card)} - {self.power_card_names[card]}!")
            else:
               
                spaces_moved = self.move_player(player_idx, card)
                print(f"{player['name']} ({player['type']}) has drawn: {self.get_color_display(card)}")
                print(f"{player['name']} ({player['type']}) moves forward {spaces_moved} spaces!")
        else:
            
            self.shuffle_deck()
            print(f"{player['name']} ({player['type']}) has shuffled the deck!")
            
    def human_turn(self, player_idx):
        """Handle human player turn"""
        player = self.players[player_idx]
        
        if not self.deck:
            print("Deck is empty! Automatically reshuffling...")
            self.create_deck(3)
            return True
            
        next_card = self.deck[0] if self.deck else "?"
        card_display = self.get_color_display(next_card)
        
       
        if next_card in self.power_cards:
            card_info = f"{card_display} ({self.power_card_names[next_card]}) POWER CARD"
        else:
            card_info = f"{card_display} card"
            
        prompt = f"{player['name']}: Would you like to [d]raw a {card_info}, [s]huffle the deck, or [q]uit?: "
        
        choice = self.get_user_input(prompt, str, ['d', 's', 'q'])
        if choice is None or choice == 'q':
            return False
            
        if choice == 'd':
            card = self.draw_card()
            if card in self.power_cards:
               
                spaces_moved = self.handle_power_card(player_idx, card)
                print(f"{player['name']} ({player['type']}) has drawn: {self.get_color_display(card)} - {self.power_card_names[card]}!")
            else:
                
                spaces_moved = self.move_player(player_idx, card)
                print(f"{player['name']} ({player['type']}) has drawn: {self.get_color_display(card)}")
                print(f"{player['name']} ({player['type']}) moves forward {spaces_moved} spaces!")
        elif choice == 's':
            self.shuffle_deck()
            print(f"{player['name']} ({player['type']}) has shuffled the deck!")
            
        return True
        
    def play_turn(self):
        """Play a single turn"""
        player_idx = self.current_player
        player = self.players[player_idx]
        
        if player['type'] == 'HUMAN':
            if not self.human_turn(player_idx):
                return False
        else:
            self.ai_turn(player_idx)
            
        
        self.current_player = (self.current_player + 1) % len(self.players)
        return True
        
    def play_game(self):
        """Main game loop"""
        print()
        if not self.setup_players():
            return
        if not self.setup_deck():
            return
            
        self.create_board()
        
        while not self.game_over:
            self.display_board()
            
            if not self.play_turn():
                break
                
            if not self.game_over:
                input("Press [ENTER] To Continue...")
                
        if self.game_over and self.winner is not None:
            self.display_board()
            winner = self.players[self.winner]
            if colors_work:
                print(f"{Fore.LIGHTYELLOW_EX + Back.GREEN + Style.BRIGHT}CONGRATULATIONS! {winner['name']} ({winner['type']}) has won the game!{Style.RESET_ALL}")
            else:
                print(f"CONGRATULATIONS! {winner['name']} ({winner['type']}) has won the game!")
            input("Press [ENTER] to return to main menu...")
            
    def show_instructions(self):
        """Display game instructions"""
        if colors_work:
            print(f"\n{Fore.LIGHTCYAN_EX + Style.BRIGHT}" + "="*60 + f"{Style.RESET_ALL}")
            print(f"{Fore.LIGHTYELLOW_EX + Style.BRIGHT}CANDY REALM! - GAME INSTRUCTIONS{Style.RESET_ALL}")
            print(f"{Fore.LIGHTCYAN_EX + Style.BRIGHT}" + "="*60 + f"{Style.RESET_ALL}")
        else:
            print("\n" + "="*60)
            print("CANDY REALM! - GAME INSTRUCTIONS")
            print("="*60)
        print("Welcome to Candy Realm, a game similar to Candy Land!")
        print()
        if colors_work:
            print(f"{Fore.LIGHTGREEN_EX + Style.BRIGHT}OBJECTIVE:{Style.RESET_ALL}")
        else:
            print("OBJECTIVE:")
        print("  Be the first player to reach any of the last 4 spaces on the board")
        print()
        if colors_work:
            print(f"{Fore.LIGHTBLUE_EX + Style.BRIGHT}HOW TO PLAY:{Style.RESET_ALL}")
        else:
            print("HOW TO PLAY:")
        print("  1. Players take turns drawing cards or shuffling the deck")
        print("  2. When you draw a card, move to the NEXT space of that color")
        print("  3. If no matching color is found ahead, you move to GOAL!")
        print("  4. The first player to reach any of the last 4 positions wins")
        print()
        if colors_work:
            print(f"{Fore.LIGHTRED_EX + Style.BRIGHT}COLORS:{Style.RESET_ALL}")
        else:
            print("COLORS:")
        for color, name in self.color_names.items():
            print(f"  {self.get_color_display(color)} = {name}")
        print()
        if colors_work:
            print(f"{Fore.LIGHTYELLOW_EX + Style.BRIGHT}POWER-UP CARDS:{Style.RESET_ALL}")
        else:
            print("POWER-UP CARDS:")
        for power, name in self.power_card_names.items():
            print(f"  {self.get_color_display(power)} = {name}")
        print("- JUMP: Leap forward 3-5 spaces instantly!")
        print("- SWAP: Switch positions with the player closest to winning!")
        print("- BOOST: Move forward 2 bonus spaces!")
        print()
        if colors_work:
            print(f"{Fore.LIGHTMAGENTA_EX + Style.BRIGHT}PLAYER ACTIONS:{Style.RESET_ALL}")
        else:
            print("PLAYER ACTIONS:")
        print("  [d]raw - Draw the top card and move forward")
        print("  [s]huffle - Shuffle the deck (strategic choice!)")
        print("  [q]uit - Quit the current game")
        print()
        if colors_work:
            print(f"{Fore.LIGHTCYAN_EX + Style.BRIGHT}GAME FEATURES:{Style.RESET_ALL}")
        else:
            print("GAME FEATURES:")
        print("- Support for 1-4 players (human and/or AI)")
        print("- Customizable deck size (1-5 copies of each card)")
        print("- Visual board representation")
        print("- AI opponents with strategic decisions")
        print("- SPECIAL POWER-UP CARDS with unique abilities!")
        print()
        if colors_work:
            print(f"{Fore.LIGHTGREEN_EX + Style.BRIGHT}MOVEMENT RULES:{Style.RESET_ALL}")
        else:
            print("MOVEMENT RULES:")
        print("- Players move to the NEXT occurrence of the drawn color")
        print("- If the color doesn't exist ahead, move to GOAL!")
        print("- WIN CONDITION: Reach any of the last 4 board positions")
        print("- This prevents infinite loops and ensures games can end")
        print()
        if colors_work:
            print(f"{Fore.LIGHTCYAN_EX + Style.BRIGHT}" + "="*60 + f"{Style.RESET_ALL}")
        else:
            print("="*60)
        input("Press [ENTER] to return to main menu...")
        
    def show_header(self):
        """Display the game header"""
        if colors_work:
            print(f"{Fore.LIGHTCYAN_EX + Style.BRIGHT}Welcome to Candy Realm!{Style.RESET_ALL}")
            print(f"{Fore.LIGHTYELLOW_EX}By: Ceylin Telli{Style.RESET_ALL}")
            print(f"{Fore.LIGHTMAGENTA_EX}-" * 65 + f"{Style.RESET_ALL}")
        else:
            print("Welcome to Candy Realm!")
            print("By: Ceylin")
            print("-" * 65)
        
    def main_menu(self):
        """Display main menu and handle user choice"""
        while True:
            if colors_work:
                prompt = f"{Fore.LIGHTWHITE_EX + Style.BRIGHT}MAIN MENU: [p]lay game, [i]nstructions, or [q]uit?: {Style.RESET_ALL}"
            else:
                prompt = "MAIN MENU: [p]lay game, [i]nstructions, or [q]uit?: "
            choice = self.get_user_input(prompt, str, ['p', 'i', 'q'])
            
            if choice is None or choice == 'q':
                if colors_work:
                    print(f"{Fore.LIGHTYELLOW_EX + Style.BRIGHT}Thanks for playing Candy Realm! Goodbye!{Style.RESET_ALL}")
                else:
                    print("Thanks for playing Candy Realm! Goodbye!")
                return
            elif choice == 'p':
                self.reset_game()
                self.play_game()
            elif choice == 'i':
                self.show_instructions()
                
    def run(self):
        """Main entry point for the game"""
        try:
            self.show_header()
            self.main_menu()
        except KeyboardInterrupt:
            print("\n\nGame interrupted. Goodbye!")
        except Exception as e:
            print(f"\nAn unexpected error occurred: {e}")
            print("Please restart the game.")

def main():
    """Main function to start the game"""
    game = CandyGame()
    game.run()

if __name__ == "__main__":
    main()