from collections import deque

def bfs(r_graph, s, t, parent):
    visited = [False] * len(r_graph)
    queue = deque([s])
    visited[s] = True
    parent[s] = -1
    while queue:
        u = queue.popleft()
        for ind, val in enumerate(r_graph[u]):
            if not visited[ind] and val > 0:
                queue.append(ind)
                visited[ind] = True
                parent[ind] = u
    return visited[t]

def edmonds_karp(graph, s, t):
    r_graph = [row[:] for row in graph]
    parent = [-1] * len(graph)
    max_flow = 0
    while bfs(r_graph, s, t, parent):
        path_flow = float('inf')
        v = t
        while v != s:
            u = parent[v]
            path_flow = min(path_flow, r_graph[u][v])
            v = parent[v]
        v = t
        while v != s:
            u = parent[v]
            r_graph[u][v] -= path_flow
            r_graph[v][u] += path_flow
            v = parent[v]
        max_flow += path_flow
    return max_flow

if __name__ == "__main__":
    oxygen_network = [
        [0, 10, 10, 0, 0, 0],
        [0, 0, 2, 4, 8, 0],
        [0, 0, 0, 0, 9, 0],
        [0, 0, 0, 0, 0, 10],
        [0, 0, 0, 6, 0, 10],
        [0, 0, 0, 0, 0, 0]
    ]
    print(f"Maximum Oxygen Flow = {edmonds_karp(oxygen_network, 0, 5)} units")
