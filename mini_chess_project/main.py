# main.py
# Mini Chess CLI Game by Kamrul Hasan

import time
from ai import minimax, alphabeta, make_move

def print_board(board):
    """Display the board in a readable format"""
    print("  a b c d")
    for i, row in enumerate(board, start=1):
        print(f"{4 - i + 1} {' '.join(row)}")
    print("  a b c d\n")


def main():
    board = [
        ['p', 'p', 'p', 'p'],
        ['.', '.', '.', '.'],
        ['.', '.', '.', '.'],
        ['P', 'P', 'P', 'P']
    ]

    print("\n♟️  Welcome to Kamrul Hasan's Mini Chess Game ♟️")
    print("----------------------------------------------")
    print("White pieces = You (Player)")
    print("Black pieces = AI\n")

    print_board(board)

    # Choose AI mode
    choice = input("Choose AI mode (1 = Minimax, 2 = Alpha-Beta Pruning): ").strip()
    if choice == "2":
        use_alpha_beta = True
        print("\nYou selected: Alpha-Beta Pruning AI 🤖\n")
    else:
        use_alpha_beta = False
        print("\nYou selected: Minimax AI 🤖\n")

    turn = 'white'

    while True:
        print_board(board)
        if turn == 'white':
            move_input = input("Enter your move (e.g. a2a1 or 'quit' to exit): ")
            if move_input.lower() == 'quit':
                print("\nGame ended. Thanks for playing, Kamrul Hasan!")
                break
            try:
                r1, c1 = 4 - int(move_input[1]), ord(move_input[0]) - ord('a')
                r2, c2 = 4 - int(move_input[3]), ord(move_input[2]) - ord('a')
                move = ((r1, c1), (r2, c2))
                board = make_move(board, move)
            except Exception:
                print("Invalid move format. Try again!")
                continue
            turn = 'black'
        else:
            print("AI is thinking...\n")
            start_time = time.time()

            if use_alpha_beta:
                _, ai_move = alphabeta(board, 3, -9999, 9999, False)
                algo_name = "Alpha-Beta Pruning"
            else:
                _, ai_move = minimax(board, 3, False)
                algo_name = "Minimax"

            end_time = time.time()
            elapsed = end_time - start_time

            print(f"AI ({algo_name}) chose: {ai_move}")
            print(f"Time taken: {elapsed:.4f} seconds\n")

            if ai_move:
                board = make_move(board, ai_move)
            turn = 'white'


if __name__ == "__main__":
    main()
