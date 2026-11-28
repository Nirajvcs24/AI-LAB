def get_neighbors(state):
    neighbors = []
    zero_idx = state.index(0)
    row, col = zero_idx // 3, zero_idx % 3

    # (row_delta, col_delta, move_name)
    directions = [
        (-1, 0, "Up"),
        (1, 0, "Down"),
        (0, -1, "Left"),
        (0, 1, "Right"),
    ]

    for dr, dc, move in directions:
        new_r, new_c = row + dr, col + dc
        if 0 <= new_r < 3 and 0 <= new_c < 3:
            new_idx = new_r * 3 + new_c
            next_state = list(state)
            next_state[zero_idx], next_state[new_idx] = (
                next_state[new_idx],
                next_state[zero_idx],
            )
            neighbors.append((next_state, move))

    return neighbors


def depth_limited_dfs(current, goal, limit, depth, path, moves, on_path):
    if current == goal:
        return path, moves

    if depth >= limit:
        return None

    for next_state, move in get_neighbors(current):
        state_key = tuple(next_state)
        if state_key not in on_path:
            on_path.add(state_key)
            result = depth_limited_dfs(
                next_state,
                goal,
                limit,
                depth + 1,
                path + [next_state],
                moves + [move],
                on_path,
            )
            on_path.remove(state_key)
            if result is not None:
                return result

    return None


def iddfs(initial, goal, max_depth=31):
    # Any solvable 8-puzzle has an optimal solution in at most 31 moves
    for limit in range(max_depth + 1):
        on_path = {tuple(initial)}
        result = depth_limited_dfs(initial, goal, limit, 0, [initial], [], on_path)
        if result is not None:
            return limit, result
    return None, None


def print_board(state):
    for i in range(0, 9, 3):
        print(state[i : i + 3])
    print()


def read_board(prompt):
    print(prompt)
    board = []
    while len(board) < 9:
        board.append(int(input()))
    return board


if __name__ == "__main__":
    initial = read_board("Enter the initial state (enter 0 for empty space):")
    goal = read_board("Enter the final state:")

    depth_found, result = iddfs(initial, goal, max_depth=31)

    if result:
        path, moves = result
        print(f"Goal reached at depth limit {depth_found}!")
        print("Total moves:", len(moves))
        print("Move sequence:", " -> ".join(moves) if moves else "None")
        print("\nState path:")
        for step_num, state in enumerate(path):
            print(f"Step {step_num}:")
            print_board(state)
    else:
        print("No solution found within the maximum depth limit.")