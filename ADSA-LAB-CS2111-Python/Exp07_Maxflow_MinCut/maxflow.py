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

def ford_fulkerson(graph, s, t):
    V = len(graph)
    r_graph = [row[:] for row in graph]
    parent = [-1] * V
    max_flow = 0

    while bfs(r_graph, s, t, parent):
        path_flow = float('Inf')
        s_node = t
        while s_node != s:
            u = parent[s_node]
            path_flow = min(path_flow, r_graph[u][s_node])
            s_node = parent[s_node]

        v = t
        while v != s:
            u = parent[v]
            r_graph[u][v] -= path_flow
            r_graph[v][u] += path_flow
            v = parent[v]

        max_flow += path_flow
    return max_flow

if __name__ == "__main__":
    graph = [
        [0, 16, 13, 0, 0, 0],
        [0, 0, 10, 12, 0, 0],
        [0, 4, 0, 0, 14, 0],
        [0, 0, 9, 0, 0, 20],
        [0, 0, 0, 7, 0, 4],
        [0, 0, 0, 0, 0, 0]
    ]
    print(f"Maximum Flow = {ford_fulkerson(graph, 0, 5)}")
