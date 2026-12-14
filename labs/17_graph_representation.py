# Graph Representation: Adjacency Matrix and Adjacency List
vertices = int(input("Enter number of vertices: "))
edges = int(input("Enter number of edges: "))

matrix = [[0] * vertices for _ in range(vertices)]
adjacency_list = [[] for _ in range(vertices)]

print("Enter each edge as: source destination (vertices numbered 0 to n-1)")
for _ in range(edges):
    u, v = map(int, input().split())
    if not (0 <= u < vertices and 0 <= v < vertices):
        print("Invalid edge; ignored.")
        continue
    matrix[u][v] = 1
    matrix[v][u] = 1  # Remove this line for a directed graph.
    adjacency_list[u].append(v)
    adjacency_list[v].append(u)  # Remove this line for a directed graph.

print("Adjacency Matrix:")
for row in matrix:
    print(*row)

print("Adjacency List:")
for vertex in range(vertices):
    print(vertex, ":", adjacency_list[vertex])
