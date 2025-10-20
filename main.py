# main.py
import chess
import math
import time

# Simple evaluation: material values
PIECE_VALUES = {
    chess.PAWN: 1,
    chess.KNIGHT: 3,
    chess.BISHOP: 3,
    chess.ROOK: 5,
    chess.QUEEN: 9,
    chess.KING: 100
}

def evaluate_board(board: chess.Board) -> int:
    """Return positive if good for White, negative if good for Black."""
    value = 0
    for piece_type, val in PIECE_VALUES.items():
        value += len(board.pieces(piece_type, chess.WHITE)) * val
        value -= len(board.pieces(piece_type, chess.BLACK)) * val
    return value

def minimax(board: chess.Board, depth: int, maximizing: bool) -> int:
    if depth == 0 or board.is_game_over():
        return evaluate_board(board)
    if maximizing:
        max_eval = -math.inf
        for move in board.legal_moves:
            board.push(move)
            eval = minimax(board, depth - 1, False)
            board.pop()
            if eval > max_eval:
                max_eval = eval
        return max_eval
    else:
        min_eval = math.inf
        for move in board.legal_moves:
            board.push(move)
            eval = minimax(board, depth - 1, True)
            board.pop()
            if eval < min_eval:
                min_eval = eval
        return min_eval

def best_move(board: chess.Board, depth: int) -> chess.Move:
    best_eval = -math.inf
    best_mv = None
    for move in board.legal_moves:
        board.push(move)
        eval = minimax(board, depth - 1, False)
        board.pop()
        if eval > best_eval:
            best_eval = eval
            best_mv = move
    return best_mv

def print_board_readable(board: chess.Board):
    # prints board with ranks 8..1 (human readable)
    print(board)

def human_vs_ai_loop(depth=2):
    board = chess.Board()
    print("Starting game. You play White. Enter moves in UCI format (e2e4).")
    while not board.is_game_over():
        print_board_readable(board)
        # Human move
        while True:
            user_move = input("Your move (or 'quit'): ").strip()
            if user_move.lower() in ('quit', 'exit'):
                print("Exiting.")
                return
            try:
                move = chess.Move.from_uci(user_move)
            except:
                print("Invalid format. Use UCI like e2e4.")
                continue
            if move in board.legal_moves:
                board.push(move)
                break
            else:
                print("Illegal move. Try again.")
        if board.is_game_over():
            break

        # AI move
        print("AI is thinking...")
        start = time.time()
        mv = best_move(board, depth)
        elapsed = time.time() - start
        if mv is None:
            print("AI has no legal move.")
            break
        board.push(mv)
        print(f"AI move: {mv}   (evaluated in {elapsed:.2f}s)")

    print_board_readable(board)
    result = board.result()
    if result == "1-0":
        print("White wins!")
    elif result == "0-1":
        print("Black wins!")
    else:
        print("Draw or stalemate.")
    print("Game over. Result:", result)

if __name__ == "__main__":
    # Change depth here or pass as command-line argument if you want
    search_depth = 2   # default depth (increase to 3 or 4 to make AI stronger)
    print("Simple Chess AI (Minimax, depth-limited).")
    print("Search depth =", search_depth)
    human_vs_ai_loop(depth=search_depth)
