class Grid:
    def __init__(self, columns: int, rows: int, start: dict, goal: dict) -> None:
        if columns <= 0 or rows <= 0:
            raise ValueError("Grid dimensions must be positive.")

        self.columns = columns
        self.rows = rows
        self.grid = [[0 for _ in range(columns)] for _ in range(rows)]
        self.start = start
        self.goal = goal

        if not self.is_inside_grid(start["x"], start["y"]):
            raise ValueError("Start position is outside the grid.")
        if not self.is_inside_grid(goal["x"], goal["y"]):
            raise ValueError("Goal position is outside the grid.")

    def is_inside_grid(self, x: int, y: int) -> bool:
        return 0 <= x < self.columns and 0 <= y < self.rows

    def display2d(self) -> None:
        for row in self.grid:
            print(" ".join(str(cell) for cell in row))

    def represent_cell_types(self) -> None:
        for row in self.grid:
            print(" ".join("Empty" if cell == 0 else "Wall" for cell in row))

    def set_walls(self, walls: list) -> None:
        for wall in walls:
            x, y = wall["x"], wall["y"]
            if not self.is_inside_grid(x, y):
                raise ValueError(f"Wall position ({x}, {y}) is outside the grid.")
            if (x, y) == (self.start["x"], self.start["y"]):
                raise ValueError("Cannot place a wall at the start position.")
            if (x, y) == (self.goal["x"], self.goal["y"]):
                raise ValueError("Cannot place a wall at the goal position.")
            self.grid[y][x] = 1

    def check_valid_cell(self, x: int, y: int) -> bool:
        return self.is_inside_grid(x, y) and self.grid[y][x] == 0

    def get_neighbors(self, x: int, y: int) -> list:
        neighbors = []
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if self.check_valid_cell(nx, ny):
                neighbors.append((nx, ny))
        return neighbors

    def display_grid(self) -> None:
        for y in range(self.rows):
            for x in range(self.columns):
                if (x, y) == (self.start["x"], self.start["y"]):
                    print("S", end=" ")
                elif (x, y) == (self.goal["x"], self.goal["y"]):
                    print("G", end=" ")
                elif self.grid[y][x] == 1:
                    print("#", end=" ")
                else:
                    print(".", end=" ")
            print()

    def display_path(self, path: list) -> None:
        path_set = set(path) if path else set()
        for y in range(self.rows):
            for x in range(self.columns):
                position = (x, y)
                if position == (self.start["x"], self.start["y"]):
                    print("S", end=" ")
                elif position == (self.goal["x"], self.goal["y"]):
                    print("G", end=" ")
                elif self.grid[y][x] == 1:
                    print("#", end=" ")
                elif position in path_set:
                    print("*", end=" ")
                else:
                    print(".", end=" ")
            print()
