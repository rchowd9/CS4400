from collections import deque

class AdjacentNode:
    def __init__(self, v):
        self.vertex = v
        self.next = None

class BidirectionalSearch:
    def __init__(self, vertices):
        self.vertices = vertices
        self.graph = [None] * vertices
        self.source_queue = deque()
        self.last_node_queue = deque()
        self.source_visited = [False] * vertices
        self.last_node_visited = [False] * vertices
        self.source_parent = [None] * vertices
        self.last_node_parent = [None] * vertices

    def add_edge(self, u, v):
        node = AdjacentNode(v)
        node.next = self.graph[u]
        self.graph[u] = node
        node = AdjacentNode(u)
        node.next = self.graph[v]
        self.graph[v] = node

    def bfs_forward(self):
        while self.source_queue:
            u = self.source_queue.popleft()
            if u in self.last_node_visited:
                return u  # meeting point
            for node in self.graph[u]:
                if not self.source_visited[node.vertex]:
                    self.source_visited[node.vertex] = True
                    self.source_parent[node.vertex] = u
                    self.source_queue.append(node.vertex)

    def bfs_backward(self):
        while self.last_node_queue:
            u = self.last_node_queue.popleft()
            if u in self.source_visited:
                return u  # meeting point
            for node in self.graph[u]:
                if not self.last_node_visited[node.vertex]:
                    self.last_node_visited[node.vertex] = True
                    self.last_node_parent[node.vertex] = u
                    self.last_node_queue.append(node.vertex)

    def search(self, start, goal):
        self.source_queue.append(start)
        self.last_node_queue.append(goal)
        self.source_visited[start] = True
        self.last_node_visited[goal] = True

        while True:
            meeting_node = self.bfs_forward()
            if meeting_node:
                return meeting_node
            meeting_node = self.bfs_backward()
            if meeting_node:
                return meeting_node

# Example usage
graph = [None] * 6
for u, v in [(0,1),(0,2),(1,3),(1,4),(2,5),(3,4)]:
    graph[u] = AdjacentNode(v)
    graph[v] = AdjacentNode(u)

bs = BidirectionalSearch(len(graph))
bs.graph = graph  # set graph directly for simplicity
print(bs.search(0, 4))
