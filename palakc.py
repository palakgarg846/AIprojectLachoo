import random # Added for computer move logic
import time   # Added for a slight delay during the computer's turn

# Define constants for clarity
player_x = 'X'
player_y = 'O'
empty_x = ' '

#All possible winning combinations
arr = [
    (1, 2, 3), (4, 5, 6), (7, 8, 9),  # Horizontal
    (1, 4, 7), (2, 5, 8), (3, 6, 9),  # Vertical
    (1, 5, 9), (3, 5, 7)             # Diagonal
]

def create_board():
    return [empty_x] * 10

def draw_board(board):
    print("\n")
    # Top row (positions 1, 2, 3)
    print(f" {board[1]} | {board[2]} | {board[3]} ")
    print("---|---|---")
    # Middle row (positions 4, 5, 6)
    print(f" {board[4]} | {board[5]} | {board[6]} ")
    print("---|---|---")
    # Bottom row (positions 7, 8, 9)
    print(f" {board[7]} | {board[8]} | {board[9]} ")
    print(" ")

def check_win_or_draw(board, mark):
    # 1. Check for a Win
    for a, b, c in arr:
        if board[a] == board[b] == board[c] == mark:
            return "WIN"
    if empty_x not in board[1:]:
        return "DRAW"

    return "RUNNING"

def validation(board, current_player_name):
    while True:
        try:
            choice = int(input(f"{current_player_name}, enter your position (1-9): "))

            if not (1 <= choice <= 9):
                print("Error: Position must be between 1 and 9.")
            elif board[choice] != empty_x:
                print(f"Error: Position {choice} is already taken by {board[choice]}.")
            else:
                return choice
        except ValueError:
            print("Error: Invalid input. Please enter a number.")
        except IndexError:
            print("Error: Invalid index selected.")

def computer_move(board):

    # Find all indices (1-9) that are currently empty
    available_moves = [i for i, mark in enumerate(board[1:], 1) if mark == empty_x]
    if available_moves:
        print("Computer is choosing a move...\n")

        time.sleep(1) 
        return random.choice(available_moves)
    return None

def choose():
    """Prompts the user to select the game mode."""
    while True:
        mode_input = input("Choose Game Mode: (1) Play with Friend or (2) Play with Computer? (1/2): ").strip()
        if mode_input == '1':
            return 'friend'
        elif mode_input == '2':
            return 'computer'
        else:
            print("Invalid choice. Please enter '1' or '2'.")

def play_game():
    board = create_board()
    
    print("--- Tic-Tac-Toe Game ---\n")
    print("Player 1 is 'X' --- Player 2 (or Computer) is 'O'\n")
    
    game_mode = choose()

    current_mark = player_x
    game_status = "RUNNING"
    
    #Setup player names based on the chosen mode
    player_names = {player_x: "Player 1 [X]"}
    if game_mode == 'computer':
        player_names[player_y] = "Computer [O]"
    else:
        player_names[player_y] = "Player 2 [O]"
        
    current_player_name = player_names[current_mark]


    while game_status == "RUNNING":
        
        # Display the board and current turn
        draw_board(board)
        print(f"\n{current_player_name}'s turn.")

        if current_mark == player_x or game_mode == 'friend':
            choice = validation(board, current_player_name)
        else:
            choice = computer_move(board)
        if choice is not None:
             board[choice] = current_mark

        game_status = check_win_or_draw(board, current_mark)

        if game_status == "RUNNING":
            if current_mark == player_x:
                current_mark = player_y
            else:
                current_mark = player_x
            current_player_name = player_names[current_mark]


    #Print final board and result
    print("\n" + "=" * 25)
    draw_board(board)
    print("=" * 25)

    if game_status == "WIN":
        print(f"\n*** CONGRATULATIONS! {current_player_name} WON! ***\n")
    elif game_status == "DRAW":
        print("\n*** GAME DRAW! ***")
    
    print("Thanks for playing!")

if __name__=="__main__":
    play_game()