board = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]


def display_board():
    print()
    print(f" {board[0]} | {board[1]} | {board[2]}")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]}")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]}")
    print()


def get_player_move(player):
    while True:
        position = input(f"Player {player}, choose a position from 1 to 9: ")

        if not position.isdigit():
            print("Please enter a valid number.")
            continue

        position = int(position)

        if position < 1 or position > 9:
            print("Please choose a number from 1 to 9.")
            continue

        if board[position - 1] in ["X", "O"]:
            print("That position is already taken.")
            continue

        board[position - 1] = player
        break


def check_winner():

    if board[0] == board[1] == board[2] in ["X", "O"]:
        return board[0]
    if board[3] == board[4] == board[5] in ["X", "O"]:
        return board[3]
    if board[6] == board[7] == board[8] in ["X", "O"]:
        return board[6]
    if board[0] == board[3] == board[6] in ["X", "O"]:
        return board[0]
    if board[1] == board[4] == board[7] in ["X", "O"]:
        return board[1]
    if board[2] == board[5] == board[8] in ["X", "O"]:
        return board[2]
    if board[0] == board[4] == board[8] in ["X", "O"]:
        return board[0]
    if board[6] == board[4] == board[2] in ["X", "O"]:
        return board[6]
    return None


current_player = "X"

for turn in range(9):
    display_board()
    get_player_move(current_player)

    winner = check_winner()

    if winner:
        display_board()
        print(f"Player {winner} wins!")
        break

    if current_player == "X":
        current_player = "O"
    else:
        current_player = "X"
else:
    display_board()
    print(f"It's a draw!")

display_board()
