import random


def solve_nqueens(n, s):
    def conflicts(state):
        return sum(
            state[i] == state[j] or abs(state[i] - state[j]) == abs(i - j)
            for i in range(n)
            for j in range(i + 1, n)
        )

    while (c := conflicts(s)) > 0:
        neighbors = []
        for i in range(n):
            for j in range(i + 1, n):
                ns = list(s)
                ns[i], ns[j] = ns[j], ns[i]
                neighbors.append((conflicts(ns), ns))
        best_c, best_s = min(neighbors, key=lambda x: x[0])
        if best_c >= c:
            s = list(s)
            random.shuffle(s)
        else:
            s = best_s
    return s


def print_board(state):
    n = len(state)
    for row in range(n):
        line = " ".join("Q" if state[col] == row else "." for col in range(n))
        print(line)


if __name__ == "__main__":
    n = int(input("Enter n: "))
    print("Enter queen positions:")
    s = []
    for _ in range(n):
        s.append(int(input()))

    solution = solve_nqueens(n, s)
    print(f"Final : {solution}")
    print("\nBoard:")
    print_board(solution)
