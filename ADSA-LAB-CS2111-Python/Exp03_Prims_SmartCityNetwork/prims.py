import sys

def min_key(key, mst_set, V):
    min_val = sys.maxsize
    min_index = -1
    for v in range(V):
        if not mst_set[v] and key[v] < min_val:
            min_val = key[v]
            min_index = v
    return min_index

def prim_mst(graph):
    V = len(graph)
    key = [sys.maxsize] * V
    parent = [-1] * V
    mst_set = [False] * V
    key[0] = 0
    parent[0] = -1

    for _ in range(V - 1):
        u = min_key(key, mst_set, V)
        mst_set[u] = True
        for v in range(V):
            if graph[u][v] and not mst_set[v] and graph[u][v] < key[v]:
                key[v] = graph[u][v]
                parent[v] = u

    print("Edge \tWeight")
    total_cost = 0
    for i in range(1, V):
        print(f"{parent[i]} - {i} \t{graph[i][parent[i]]}")
        total_cost += graph[i][parent[i]]
    print(f"Total cost of MST: {total_cost}")

if __name__ == "__main__":
    graph = [
        [0, 2, 0, 6, 0],
        [2, 0, 3, 8, 5],
        [0, 3, 0, 0, 7],
        [6, 8, 0, 0, 9],
        [0, 5, 7, 9, 0]
    ]
    prim_mst(graph)
