# Write code for tic tac toe
# 1. Create a 3x3 board
# 2. Allow players to take turns placing their marks
# 3. Check for a win or a draw after each turn
# 4. Display the board after each turn
# 5. End the game when there's a win or a draw
# 6. Print the winner or declare a draw
# 7. Allow players to restart the game
# 8. Handle invalid inputs gracefully
# 9. Print the Game Over message

def greet():
    print("Welcome to Tic Tac Toe!")
    print("Players take turns placing their marks (X or O) on a 3x3 board.")
    print("Let's start the game!")

def print_board(board):
    print("\n")
    for row in board:
        print(" | ".join(row))
        print("-" * 9)
    print("\n")

def check_win(board, mark):
    # Check rows, columns, and diagonals
    for i in range(3):
        if all([cell == mark for cell in board[i]]):
            return True
        if all([board[j][i] == mark for j in range(3)]):
            return True
    if all([board[i][i] == mark for i in range(3)]):
        return True
    if all([board[i][2-i] == mark for i in range(3)]):
        return True
    return False

def check_draw(board):
    return all([cell != " " for row in board for cell in row])

def get_move(player):
    while True:
        try:
            move = input(f"Player {player}, enter your move (row and column: 1 1): ")
            row, col = map(int, move.strip().split())
            if row in [1,2,3] and col in [1,2,3]:
                return row-1, col-1
            else:
                print("Invalid input. Please enter numbers between 1 and 3.")
        except Exception:
            print("Invalid input format. Please enter row and column separated by a space.")

def play_game():
    board = [[" " for _ in range(3)] for _ in range(3)]
    current_player = "X"
    print_board(board)
    while True:
        row, col = get_move(current_player)
        if board[row][col] != " ":
            print("Cell already taken. Try again.")
            continue
        board[row][col] = current_player
        print_board(board)
        if check_win(board, current_player):
            print(f"Player {current_player} wins!")
            print("Game Over")
            break
        if check_draw(board):
            print("It's a draw!")
            print("Game Over")
            break
        current_player = "O" if current_player == "X" else "X"

def main():
    greet()
    while True:
        play_game()
        again = input("Do you want to play again? (y/n): ").lower()
        if again != "y":
            print("Thanks for playing!")
            break

if __name__ == "__main__":
    main()