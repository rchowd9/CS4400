def dls(node, goal, depth, graph):
    if depth == 0:
        return node == goal
    if depth > 0:
        for child in graph.get(node, []):
            if dls(child, goal, depth - 1, graph):
                return True
    return False

def iddfs(start, goal, graph, max_depth=50):
    for depth in range(max_depth + 1):
        if dls(start, goal, depth, graph):
            return True
    return False

# Example graph (adjacency list)
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'E': ['G']
}

print(iddfs('A', 'G', graph))  # True
