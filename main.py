import random
import time


def count_attacks(board):
    attacks = 0
    for i in range(8):
        for j in range(i + 1, 8):  # i+1: aynı çifti iki kez sayma
            # aynı satır mı?
            if board[i] == board[j]:
                attacks += 1
            # çapraz mı?
            if abs(board[i] - board[j]) == abs(i - j):
                attacks += 1

    return attacks

def get_best_neighbor(board):
    best_board = board[:]       # şu ana kadar en iyi tahta (başlangıçta mevcut tahta)
    best_h = count_attacks(board)  # şu ana kadar en iyi h

    for col in range(8):           # her sütun için
        for row in range(8):       # o sütunda her satır için
            if board[col] == row:  # zaten burada, taşıma yok
                continue

            # geçici komşu tahtası oluştur
            neighbor = board[:]    # mevcut tahtanın kopyası
            neighbor[col] = row    # sadece bu veziri taşı

            # bu komşu ne kadar iyi?
            h = count_attacks(neighbor)

            # şimdiye kadarki en iyiden daha iyi mi?
            if h < best_h:
                best_h = h
                best_board = neighbor[:]  # en iyiyi güncelle

    return best_board, best_h


def hill_climbing_with_restart():
    restarts = 0
    moves = 0

    board = [random.randint(0, 7) for _ in range(8)]  # rastgele başlangıç

    while True:
        neighbor, neighbor_h = get_best_neighbor(board)
        current_h = count_attacks(board)

        if neighbor_h == 0:
            # ÇÖZÜM BULUNDU
            return board, moves, restarts

        if neighbor_h < current_h:
            # Daha iyi komşu var → oraya git
            board = neighbor
            moves += 1
        else:
            # Local minimum'a takıldık → Random Restart
            board = [random.randint(0, 7) for _ in range(8)]
            restarts += 1


# 10 kez çöz, tablo oluştur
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

# 11. satır: ortalamalar
print("-" * 45)
print(f"{'Average':<10} {total_moves / 10:<10.1f} {total_restarts / 10:<12.1f} {total_time / 10:.4f}")