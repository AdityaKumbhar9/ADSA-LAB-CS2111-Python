def vertex_cover(edges, k):
    if not edges:
        return []
    if k == 0:
        return None
    u, v = edges[0]
    res_u = vertex_cover([e for e in edges if u not in e], k - 1)
    if res_u is not None:
        return [u] + res_u
    res_v = vertex_cover([e for e in edges if v not in e], k - 1)
    if res_v is not None:
        return [v] + res_v
    return None

if __name__ == "__main__":
    edges = [(0, 1), (0, 2), (1, 2), (2, 3)]
    k = 2
    cover = vertex_cover(edges, k)
    if cover is not None:
        print(f"Vertex cover of size <= {k} found: {cover}")
    else:
        print(f"No vertex cover of size <= {k} exists.")
