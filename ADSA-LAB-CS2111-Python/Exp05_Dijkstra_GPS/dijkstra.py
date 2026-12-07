import sys

def min_distance(dist, spt_set, vertices):
    min_val = sys.maxsize
    min_index = 0
    for v in range(vertices):
        if not spt_set[v] and dist[v] <= min_val:
            min_val = dist[v]
            min_index = v
    return min_index

def dijkstra(graph, src):
    vertices = len(graph)
    dist = [sys.maxsize] * vertices
    spt_set = [False] * vertices
    dist[src] = 0

    for _ in range(vertices - 1):
        u = min_distance(dist, spt_set, vertices)
        spt_set[u] = True
        for v in range(vertices):
            if (not spt_set[v] and graph[u][v] != 0 and 
                dist[u] != sys.maxsize and dist[u] + graph[u][v] < dist[v]):
                dist[v] = dist[u] + graph[u][v]

    print(f"Vertex   Distance from Source {src}")
    for i in range(vertices):
        print(f"{i} \t\t {dist[i]}")

if __name__ == "__main__":
    graph = [
        [0, 4, 1, 0, 0],
        [4, 0, 2, 5, 0],
        [1, 2, 0, 8, 10],
        [0, 5, 8, 0, 2],
        [0, 0, 10, 2, 0]
    ]
    dijkstra(graph, 0)
