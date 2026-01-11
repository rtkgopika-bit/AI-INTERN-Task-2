def print_board(board):
    for row in board:
        print(" | ".join(row))
        print("-" * 17)
def check_winner(board, player):
    n = 4
    for i in range(n):
        if all(board[i][c] == player for c in range(n)):
            return True
        if all(board[r][i] == player for r in range(n)):
            return True
    if all(board[i][i] == player for i in range(n)):
        return True
    if all(board[i][n - 1 - i] == player for i in range(n)):
        return True
    return False
def tic_tac_toe():
    n = 4
    board = [[" " for _ in range(n)] for _ in range(n)]
    player = "X"

    while True:
        print_board(board)
        move = input(f"Player {player}, Dare To Win😇(1-16): ")
        if not move.isdigit():
            print("❌ Invalid input! Enter a number 1-16.")
            continue
        pos = int(move)
        if pos < 1 or pos > 16:
            print("❌ Invalid position! Must be 1-16.")
            continue
        row = (pos - 1) // n
        col = (pos - 1) % n

        if board[row][col] != " ":
            print("❌ sorry,Spot already taken!Try again🙃")
            continue

        board[row][col] = player

        if check_winner(board, player):
            print_board(board)
            print(f"🎉 Player {player} wins🥳!")
            break

        if all(board[r][c] != " " for r in range(n) for c in range(n)):
            print_board(board)
            print("🤝 It's a tie!")
            break

        player = "O" if player == "X" else "X"
tic_tac_toe()
