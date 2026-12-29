from collections import deque


class BFS:
    def __init__(self, grid):
        self.grid = grid

    def search(self):
        start = (self.grid.start["x"], self.grid.start["y"])
        goal = (self.grid.goal["x"], self.grid.goal["y"])

        if not self.grid.check_valid_cell(*start):
            raise ValueError("Start position is invalid or blocked.")
        if not self.grid.check_valid_cell(*goal):
            raise ValueError("Goal position is invalid or blocked.")

        queue = deque([start])
        visited = {start}
        parent = {start: None}
        visited_count = 0

        while queue:
            current = queue.popleft()
            visited_count += 1
            if current == goal:
                break
            for neighbor in self.grid.get_neighbors(*current):
                if neighbor not in visited:
                    visited.add(neighbor)
                    parent[neighbor] = current
                    queue.append(neighbor)

        if goal not in parent:
            return None, visited_count

        path = []
        current = goal
        while current is not None:
            path.append(current)
            current = parent[current]
        path.reverse()
        return path, visited_count
