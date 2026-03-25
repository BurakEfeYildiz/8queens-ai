import random
import time


def count_attacks(board):
    attacks = 0
    for i in range(8):
        for j in range(i + 1, 8):  # i+1: avoid counting the same pair twice
            # Are they on the same row?
            if board[i] == board[j]:
                attacks += 1
            # Are they on the same diagonal?
            if abs(board[i] - board[j]) == abs(i - j):
                attacks += 1

    return attacks


def get_best_neighbor(board):
    best_board = board[:]  # Best board found so far
    best_h = count_attacks(board)  # Best heuristic value found so far

    for col in range(8):  # For each column
        for row in range(8):  # Try every row in that column
            if board[col] == row:  # Already there, no move needed
                continue

            # Create a temporary neighbor board
            neighbor = board[:]
            neighbor[col] = row  # Move only this queen

            # Evaluate this neighbor
            h = count_attacks(neighbor)

            # Is it better than the best one so far?
            if h < best_h:
                best_h = h
                best_board = neighbor[:]

    return best_board, best_h


def hill_climbing_with_restart():
    restarts = 0
    moves = 0

    board = [random.randint(0, 7) for _ in range(8)]  # Random starting board

    while True:
        neighbor, neighbor_h = get_best_neighbor(board)
        current_h = count_attacks(board)

        if neighbor_h == 0:
            # Solution found
            return board, moves, restarts

        if neighbor_h < current_h:
            # Better neighbor found, move there
            board = neighbor
            moves += 1
        else:
            # Stuck in a local minimum, use random restart
            board = [random.randint(0, 7) for _ in range(8)]
            restarts += 1


# Solve the problem 10 times and print a table
print(f"{'Process':<10} {'Moves':<10} {'Restarts':<12} {'Time (s)':<10}")
print("-" * 45)

total_moves, total_restarts, total_time = 0, 0, 0

for i in range(1, 11):
    start = time.time()
    solution, moves, restarts = hill_climbing_with_restart()
    elapsed = time.time() - start

    total_moves += moves
    total_restarts += restarts
    total_time += elapsed

    print(f"{i:<10} {moves:<10} {restarts:<12} {elapsed:.4f}")

print("-" * 45)
print(
    f"{'Average':<10} {total_moves / 10:<10.1f} "
    f"{total_restarts / 10:<12.1f} {total_time / 10:.4f}"
)
