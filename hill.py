import random

N = 8  

def random_board():
    return [random.randint(0, N - 1) for _ in range(N)]

def calculate_conflicts(board):
    conflicts = 0
    for i in range(N):
        for j in range(i + 1, N):
            if board[i] == board[j] or abs(board[i] - board[j]) == abs(i - j):
                conflicts += 1
    return conflicts

def get_neighbors(board):
    neighbors = []
    for col in range(N):
        for row in range(N):
            if row != board[col]:
                new_board = board.copy()
                new_board[col] = row
                neighbors.append(new_board)
    return neighbors

def hill_climbing():
    current = random_board()
    current_conflicts = calculate_conflicts(current)

    while True:
        neighbors = get_neighbors(current)
        next_state = min(neighbors, key=calculate_conflicts)
        next_conflicts = calculate_conflicts(next_state)

        if next_conflicts >= current_conflicts:
            break  
        current, current_conflicts = next_state, next_conflicts

    return current, current_conflicts


solution, conflicts = hill_climbing()
print("Hill Climbing Solution:", solution)
print("Conflicts:", conflicts)
