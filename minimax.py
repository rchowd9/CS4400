from math import inf

AI = "X"
HUMAN = "O"
EMPTY = " "


def print_board(board):
    for row in board:
        print(" | ".join(row))
        print("-" * 9)


def available_moves(board):
    return [
        (row, col)
        for row in range(3)
        for col in range(3)
        if board[row][col] == EMPTY
    ]


def winner(board):
    lines = []

    # Rows
    lines.extend(board)

    # Columns
    lines.extend([
        [board [^0^][col], board [^1^][col], board [^2^][col]]
        for col in range(3)
    ])

    # Diagonals
    lines.append([board [^0^] [^0^], board [^1^] [^1^], board [^2^] [^2^]])
    lines.append([board [^0^] [^2^], board [^1^] [^1^], board [^2^] [^0^]])

    for line in lines:
        if line [^0^] != EMPTY and line.count(line [^0^]) == 3:
            return line [^0^]

    return None


def terminal_score(board, depth):
    """
    Returns:
        +10 for an AI win
        -10 for a human win
          0 for a draw or unfinished game
    """
    result = winner(board)

    if result == AI:
        return 10 + depth       # Prefer faster wins
    if result == HUMAN:
        return depth - 10       # Prefer slower losses
    return 0


def minimax(board, depth, maximizing, alpha, beta):
    """
    Returns the best score for the current board.
    """

    result = winner(board)

    # Stop at a win, loss, or draw
    if result is not None:
        return terminal_score(board, depth)

    moves = available_moves(board)

    if not moves:
        return 0

    if maximizing:
        best_score = -inf

        for row, col in moves:
            board[row][col] = AI

            score = minimax(
                board,
                depth - 1,
                False,
                alpha,
                beta
            )

            board[row][col] = EMPTY

            best_score = max(best_score, score)
            alpha = max(alpha, best_score)

            # Alpha-beta pruning
            if beta <= alpha:
                break

        return best_score

    else:
        best_score = inf

        for row, col in moves:
            board[row][col] = HUMAN

            score = minimax(
                board,
                depth - 1,
                True,
                alpha,
                beta
            )

            board[row][col] = EMPTY

            best_score = min(best_score, score)
            beta = min(beta, best_score)

            # Alpha-beta pruning
            if beta <= alpha:
                break

        return best_score


def best_move(board):
    best_score = -inf
    move = None

    for row, col in available_moves(board):
        board[row][col] = AI

        score = minimax(
            board,
            depth=8,
            maximizing=False,
            alpha=-inf,
            beta=inf
        )

        board[row][col] = EMPTY

        if score > best_score:
            best_score = score
            move = (row, col)

    return move


def play():
    board = [
        [EMPTY, EMPTY, EMPTY],
        [EMPTY, EMPTY, EMPTY],
        [EMPTY, EMPTY, EMPTY],
    ]

    print("You are O. The AI is X.")
    print_board(board)

    while True:
        # Human move
        try:
            row = int(input("Enter row (1-3): ")) - 1
            col = int(input("Enter column (1-3): ")) - 1
        except ValueError:
            print("Enter numbers from 1 to 3.")
            continue

        if (
            row not in range(3)
            or col not in range(3)
            or board[row][col] != EMPTY
        ):
            print("Invalid move.")
            continue

        board[row][col] = HUMAN
        print_board(board)

        if winner(board) == HUMAN:
            print("You win!")
            break

        if not available_moves(board):
            print("Draw!")
            break

        # AI move
        row, col = best_move(board)
        board[row][col] = AI

        print("\nAI move:")
        print_board(board)

        if winner(board) == AI:
            print("AI wins!")
            break

        if not available_moves(board):
            print("Draw!")
            break


if __name__ == "__main__":
    play()
