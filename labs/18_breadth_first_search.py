# Breadth-First Search (BFS) - undirected graph
from collections import deque

vertices = int(input("Enter number of vertices: "))
edges = int(input("Enter number of edges: "))
graph = [[] for _ in range(vertices)]

print("Enter edges as: source destination (0-based vertices)")
for _ in range(edges):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)

start = int(input("Enter starting vertex: "))
visited = [False] * vertices
queue = deque([start])
visited[start] = True
order = []

while queue:
    vertex = queue.popleft()
    order.append(vertex)
    for neighbor in graph[vertex]:
        if not visited[neighbor]:
            visited[neighbor] = True
            queue.append(neighbor)

print("BFS traversal:", order)
