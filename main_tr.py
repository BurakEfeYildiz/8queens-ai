import random
import time


def count_attacks(board):
    attacks = 0
    for i in range(8):
        for j in range(i + 1, 8):  # i+1: ayni cifti iki kez sayma
            # Ayni satirda mi?
            if board[i] == board[j]:
                attacks += 1
            # Caprazda mi?
            if abs(board[i] - board[j]) == abs(i - j):
                attacks += 1

    return attacks


def get_best_neighbor(board):
    best_board = board[:]  # Su ana kadarki en iyi tahta
    best_h = count_attacks(board)  # Su ana kadarki en iyi h degeri

    for col in range(8):  # Her sutun icin
        for row in range(8):  # O sutunda her satir icin
            if board[col] == row:  # Zaten burada, tasima yok
                continue

            # Gecici komsu tahtasi olustur
            neighbor = board[:]
            neighbor[col] = row  # Sadece bu veziri tasi

            # Bu komsu ne kadar iyi?
            h = count_attacks(neighbor)

            # Simdiye kadarki en iyiden daha iyi mi?
            if h < best_h:
                best_h = h
                best_board = neighbor[:]

    return best_board, best_h


def hill_climbing_with_restart():
    restarts = 0
    moves = 0

    board = [random.randint(0, 7) for _ in range(8)]  # Rastgele baslangic

    while True:
        neighbor, neighbor_h = get_best_neighbor(board)
        current_h = count_attacks(board)

        if neighbor_h == 0:
            # Cozum bulundu
            return board, moves, restarts

        if neighbor_h < current_h:
            # Daha iyi komsu var, oraya git
            board = neighbor
            moves += 1
        else:
            # Yerel minimuma takildik, random restart yap
            board = [random.randint(0, 7) for _ in range(8)]
            restarts += 1


# 10 kez cozum bulup tablo yazdir
print(f"{'Surec':<10} {'Hamle':<10} {'Restart':<12} {'Sure (sn)':<10}")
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
    f"{'Ortalama':<10} {total_moves / 10:<10.1f} "
    f"{total_restarts / 10:<12.1f} {total_time / 10:.4f}"
)
