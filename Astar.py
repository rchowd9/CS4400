import heapq

class Cell:
    def __init__(self, row, col):
        self.row = row
        self.col = col
        self.g = float('inf')  # cost from start
        self.h = 0.0          # heuristic
        self.f = float('inf')  # total cost
        self.parent = None

def heuristic(a, b):
    return ((a[0] - b[0])**2 + (a[1] - b[1])**2) ** 0.5

def a_star(grid, start, goal):
    open_set = [(0, start)]  # (f, cell)
    closed_set = set()

    while open_set:
        _, current = heapq.heappop(open_set)
        if current in closed_set:
            continue
        if current == goal:
            # Reconstruct path
            path = [current]
            while current.parent:
                current = current.parent
                path.append(current)
            return path[::-1]

        closed_set.add(current)

        for dr, dc in [(-1,0), (1,0), (0,-1), (0,1)]:
            neighbor = (current.row + dr, current.col + dc)
            if 0 <= neighbor[0] < len(grid) and 0 <= neighbor[1] < len(grid[0]) and grid[neighbor[0]][neighbor[1]] == 1:
                if neighbor not in closed_set:
                    g_cost = current.g + 1
                    h_cost = heuristic(neighbor, goal)
                    f_cost = g_cost + h_cost
                    if g_cost < neighbor.g:
                        neighbor.g = g_cost
                        neighbor.h = h_cost
                        neighbor.f = f_cost
                        neighbor.parent = current
                        heapq.heappush(open_set, (f_cost, neighbor))
    return None  # No path found

# Example usage
grid = [
    [1, 1, 1, 1, 1],
    [1, 0, 0, 1, 1],
    [1, 0, 1, 1, 1],
    [1, 1, 1, 1, 1]
]
start = (0, 0)
goal = (3, 4)
path = a_star(grid, start, goal)
print("Path:", path)
