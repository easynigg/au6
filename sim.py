import random
import math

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

def simulated_annealing():
    current = random_board()
    T = 100.0
    T_min = 1e-3
    alpha = 0.99

    while T > T_min:
        next_state = current.copy()
        col = random.randint(0, N - 1)
        row = random.randint(0, N - 1)
        next_state[col] = row

        delta_E = calculate_conflicts(current) - calculate_conflicts(next_state)

        if delta_E > 0 or random.uniform(0, 1) < math.exp(delta_E / T):
            current = next_state

        if calculate_conflicts(current) == 0:
            break

        T *= alpha

    return current, calculate_conflicts(current)

# Run
solution, conflicts = simulated_annealing()
print("Simulated Annealing Solution:", solution)
print("Conflicts:", conflicts)
