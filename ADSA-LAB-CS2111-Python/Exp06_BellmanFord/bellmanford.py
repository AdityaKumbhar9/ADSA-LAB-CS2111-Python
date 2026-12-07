import math

class Edge:
    def __init__(self, src, dest, weight):
        self.src = src
        self.dest = dest
        self.weight = weight

def convert_rate(rate):
    return -math.log(rate)

def bellman_ford(V, edges):
    dist = [0.0] * V
    for _ in range(V - 1):
        for edge in edges:
            if dist[edge.src] + edge.weight < dist[edge.dest]:
                dist[edge.dest] = dist[edge.src] + edge.weight

    for edge in edges:
        if dist[edge.src] + edge.weight < dist[edge.dest]:
            print("Arbitrage opportunity detected!")
            return
    print("No arbitrage opportunity exists.")

if __name__ == "__main__":
    edges = [
        Edge(0, 1, convert_rate(0.9)),
        Edge(1, 2, convert_rate(0.8)),
        Edge(2, 0, convert_rate(1.5))
    ]
    bellman_ford(3, edges)
