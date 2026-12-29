from grid import Grid
from bfs import BFS


def create_grid(columns, rows, start, goal, walls=None):
    grid = Grid(columns, rows, start, goal)
    if walls:
        grid.set_walls(walls)
    return grid


def verify_path(grid, path):
    if not path:
        return False
    start = (grid.start["x"], grid.start["y"])
    goal = (grid.goal["x"], grid.goal["y"])
    if path[0] != start or path[-1] != goal:
        return False
    for index, (x, y) in enumerate(path):
        if not grid.check_valid_cell(x, y):
            return False
        if index > 0:
            previous_x, previous_y = path[index - 1]
            distance = abs(x - previous_x) + abs(y - previous_y)
            if distance != 1:
                return False
    return True


def run_test(name, grid):
    print(f"\n{'=' * 45}")
    print(name)
    print("=" * 45)
    print("\nOriginal grid:")
    grid.display_grid()

    path, visited_count = BFS(grid).search()
    if path is not None:
        valid = verify_path(grid, path)
        print("\nShortest path:", path)
        print("Path length (moves):", len(path) - 1)
        print("Visited cells:", visited_count)
        print("Path verification:", "Passed" if valid else "FAILED")
        print("\nPath visualization:")
        grid.display_path(path)
        assert valid, f"{name}: returned path is invalid."
    else:
        print("\nNo path found.")
        print("Visited cells:", visited_count)
    return path, visited_count


def test_wall_grid():
    start = {"x": 0, "y": 0}
    goal = {"x": 4, "y": 4}
    walls = [
        {"x": 2, "y": 0}, {"x": 2, "y": 1},
        {"x": 0, "y": 2}, {"x": 1, "y": 3},
        {"x": 2, "y": 3}
    ]
    grid = create_grid(5, 5, start, goal, walls)
    path, _ = run_test("TEST 1: Grid with walls", grid)
    assert path is not None


def test_shortest_path():
    start = {"x": 0, "y": 1}
    goal = {"x": 4, "y": 2}
    walls = [
        {"x": 2, "y": 1},
        {"x": 2, "y": 2},
        {"x": 2, "y": 3}
    ]
    grid = create_grid(5, 5, start, goal, walls)
    path, _ = run_test("TEST 2: Shortest-path guarantee", grid)
    assert path is not None
    assert len(path) - 1 == 7


def test_no_path():
    start = {"x": 0, "y": 0}
    goal = {"x": 4, "y": 4}
    walls = [{"x": 2, "y": y} for y in range(5)]
    grid = create_grid(5, 5, start, goal, walls)
    path, count = run_test("TEST 3: No possible path", grid)
    assert path is None
    assert count > 0


def test_start_next_to_goal():
    start = {"x": 0, "y": 0}
    goal = {"x": 1, "y": 0}
    grid = create_grid(5, 5, start, goal)
    path, _ = run_test("TEST 4: Start next to goal", grid)
    assert path is not None and len(path) == 2


def test_start_equals_goal():
    start = {"x": 2, "y": 2}
    goal = {"x": 2, "y": 2}
    grid = create_grid(5, 5, start, goal)
    path, count = run_test("TEST 5: Start equals goal", grid)
    assert path == [(2, 2)]
    assert count == 1


def test_goal_surrounded():
    start = {"x": 0, "y": 0}
    goal = {"x": 2, "y": 2}
    walls = [
        {"x": 1, "y": 2}, {"x": 3, "y": 2},
        {"x": 2, "y": 1}, {"x": 2, "y": 3}
    ]
    grid = create_grid(5, 5, start, goal, walls)
    path, _ = run_test("TEST 6: Goal surrounded", grid)
    assert path is None


def test_start_surrounded():
    start = {"x": 2, "y": 2}
    goal = {"x": 4, "y": 4}
    walls = [
        {"x": 1, "y": 2}, {"x": 3, "y": 2},
        {"x": 2, "y": 1}, {"x": 2, "y": 3}
    ]
    grid = create_grid(5, 5, start, goal, walls)
    path, count = run_test("TEST 7: Start surrounded", grid)
    assert path is None
    assert count == 1


def test_invalid_wall():
    grid = create_grid(5, 5, {"x": 0, "y": 0}, {"x": 4, "y": 4})
    try:
        grid.set_walls([{"x": 8, "y": 8}])
    except ValueError:
        print("\nTEST 8: Invalid wall - Passed")
    else:
        raise AssertionError("Invalid wall was accepted.")


def test_invalid_positions():
    try:
        Grid(5, 5, {"x": 8, "y": 0}, {"x": 4, "y": 4})
    except ValueError:
        print("\nTEST 9A: Invalid start - Passed")
    else:
        raise AssertionError("Invalid start was accepted.")
    try:
        Grid(5, 5, {"x": 0, "y": 0}, {"x": 8, "y": 4})
    except ValueError:
        print("TEST 9B: Invalid goal - Passed")
    else:
        raise AssertionError("Invalid goal was accepted.")


def test_10x10():
    start = {"x": 0, "y": 0}
    goal = {"x": 9, "y": 9}
    walls = [
        {"x": 3, "y": 0}, {"x": 3, "y": 1},
        {"x": 3, "y": 2}, {"x": 3, "y": 3},
        {"x": 6, "y": 5}, {"x": 6, "y": 6},
        {"x": 6, "y": 7}
    ]
    grid = create_grid(10, 10, start, goal, walls)
    path, _ = run_test("TEST 10: 10x10 grid", grid)
    assert path is not None


def main():
    tests = [
        test_wall_grid,
        test_shortest_path,
        test_no_path,
        test_start_next_to_goal,
        test_start_equals_goal,
        test_goal_surrounded,
        test_start_surrounded,
        test_invalid_wall,
        test_invalid_positions,
        test_10x10
    ]
    for test in tests:
        test()
    print("\nALL BFS TESTS COMPLETED SUCCESSFULLY!")


if __name__ == "__main__":
    main()
