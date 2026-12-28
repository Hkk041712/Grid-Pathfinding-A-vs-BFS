
from collections import deque


class BFS:
    def __init__(self, grid):
        self.grid = grid

    def search(self):
        # 1. Get start and goal coordinates
        start = (self.grid.start['x'], self.grid.start['y'])
        goal = (self.grid.goal['x'], self.grid.goal['y'])

        # 2. Validate start and goal
        if not self.grid.check_valid_cell(*start):
            raise ValueError("Start position is invalid or blocked.")

        if not self.grid.check_valid_cell(*goal):
            raise ValueError("Goal position is invalid or blocked.")

        # 3. Initialize queue
        queue = deque([start])

        # 4. Track visited cells and parents
        visited = {start}
        parent = {start: None}
        visited_count = 0

        # 5. BFS exploration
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

        # 6. Reconstruct shortest path
        path = []

        if goal in parent:
            current = goal

            while current is not None:
                path.append(current)
                current = parent[current]

            path.reverse()
        else:
            path = None

        # 7. Return results
        return path, visited_count
