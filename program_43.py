
# Program 43: Find Euler Path in an Undirected Graph

from collections import defaultdict, deque

def find_euler_path(n, edges):
    graph = defaultdict(list)
    degree = [0] * n

    for i, (u, v) in enumerate(edges):
        graph[u].append((v, i))
        graph[v].append((u, i))
        degree[u] += 1
        degree[v] += 1

    odd = [i for i in range(n) if degree[i] % 2 == 1]

    print("Node Degrees:")
    for i in range(n):
        print(i, "->", degree[i])

    print("Odd Degree Nodes:", odd)

    if len(odd) not in (0, 2):
        print("Euler Path Exists: False")
        return

    # Check connectivity of all non-isolated vertices
    active = [i for i in range(n) if degree[i] > 0]

    if not active:
        print("Euler Path Exists: True")
        print("Euler Path: []")
        return

    visited = set()
    queue = deque([active[0]])
    visited.add(active[0])

    while queue:
        u = queue.popleft()

        for v, _ in graph[u]:
            if v not in visited:
                visited.add(v)
                queue.append(v)

    if any(v not in visited for v in active):
        print("Euler Path Exists: False")
        return

    start = odd[0] if odd else active[0]
    print("Euler Path Exists: True")
    print("Start Node:", start)

    # Hierholzer's algorithm
    used = [False] * len(edges)
    stack = [start]
    path = []

    while stack:
        u = stack[-1]

        while graph[u] and used[graph[u][-1][1]]:
            graph[u].pop()

        if not graph[u]:
            path.append(stack.pop())
        else:
            v, edge_id = graph[u].pop()

            if not used[edge_id]:
                used[edge_id] = True
                stack.append(v)

    path.reverse()

    print("Euler Path:", " -> ".join(map(str, path)))


n = int(input("Enter number of vertices: "))
m = int(input("Enter number of edges: "))

edges = []

for i in range(m):
    u, v = map(int, input("Enter edge (u v): ").split())
    edges.append((u, v))

find_euler_path(n, edges)
