import heapq

def uniform_cost_search(graph, start, goal):
    frontier = [(0, start)]              # (cost, node)
    best_g = {start: 0}                  # best cost to each node
    parent = {start: None}
    expanded = []

    while frontier:
        g, node = heapq.heappop(frontier)

        if node in expanded:
            continue
        expanded.append(node)

        if node == goal:                 # goal test on expansion
            path = []
            while node is not None:
                path.append(node)
                node = parent[node]
            return g, path[::-1], expanded

        for nxt, cost in graph[node].items():
            new_g = g + cost
            if new_g < best_g.get(nxt, float("inf")):
                best_g[nxt] = new_g
                parent[nxt] = node
                heapq.heappush(frontier, (new_g, nxt))

    return float("inf"), [], expanded
