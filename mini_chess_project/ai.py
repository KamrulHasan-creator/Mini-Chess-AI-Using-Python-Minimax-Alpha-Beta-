# ai.py
# Mini Chess AI Logic by Kamrul Hasan

import math

def evaluate_board(board):
    """Simple evaluation function for demonstration"""
    score = 0
    for row in board:
        for cell in row:
            if cell == 'P':
                score += 1
            elif cell == 'p':
                score -= 1
            elif cell == 'K':
                score += 5
            elif cell == 'k':
                score -= 5
    return score


def get_all_moves(board, player):
    """Generate simple pawn moves for demonstration"""
    moves = []
    for r in range(4):
        for c in range(4):
            if player == 'white' and board[r][c] == 'P' and r > 0 and board[r-1][c] == '.':
                moves.append(((r, c), (r - 1, c)))
            elif player == 'black' and board[r][c] == 'p' and r < 3 and board[r+1][c] == '.':
                moves.append(((r, c), (r + 1, c)))
    return moves


def make_move(board, move):
    """Return new board after making a move"""
    new_board = [row[:] for row in board]
    (r1, c1), (r2, c2) = move
    new_board[r2][c2] = new_board[r1][c1]
    new_board[r1][c1] = '.'
    return new_board


def minimax(board, depth, is_maximizing):
    """Minimax algorithm"""
    if depth == 0:
        return evaluate_board(board), None

    moves = get_all_moves(board, 'white' if is_maximizing else 'black')
    if not moves:
        return evaluate_board(board), None

    best_move = None
    if is_maximizing:
        max_eval = -math.inf
        for move in moves:
            eval, _ = minimax(make_move(board, move), depth - 1, False)
            if eval > max_eval:
                max_eval = eval
                best_move = move
        return max_eval, best_move
    else:
        min_eval = math.inf
        for move in moves:
            eval, _ = minimax(make_move(board, move), depth - 1, True)
            if eval < min_eval:
                min_eval = eval
                best_move = move
        return min_eval, best_move


def alphabeta(board, depth, alpha, beta, is_maximizing):
    """Alpha-Beta Pruning algorithm"""
    if depth == 0:
        return evaluate_board(board), None

    moves = get_all_moves(board, 'white' if is_maximizing else 'black')
    if not moves:
        return evaluate_board(board), None

    best_move = None
    if is_maximizing:
        max_eval = -math.inf
        for move in moves:
            eval, _ = alphabeta(make_move(board, move), depth - 1, alpha, beta, False)
            if eval > max_eval:
                max_eval = eval
                best_move = move
            alpha = max(alpha, eval)
            if beta <= alpha:
                break
        return max_eval, best_move
    else:
        min_eval = math.inf
        for move in moves:
            eval, _ = alphabeta(make_move(board, move), depth - 1, alpha, beta, True)
            if eval < min_eval:
                min_eval = eval
                best_move = move
            beta = min(beta, eval)
            if beta <= alpha:
                break
        return min_eval, best_move
