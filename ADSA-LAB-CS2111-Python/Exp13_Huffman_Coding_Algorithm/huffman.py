import heapq

class Node:
    def __init__(self, char, freq):
        self.char, self.freq = char, freq
        self.left = self.right = None
    def __lt__(self, other):
        return self.freq < other.freq

def print_codes(node, code=""):
    if not node:
        return
    if not node.left and not node.right:
        print(f"Character '{node.char}' -> Code: {code}")
    print_codes(node.left, code + "0")
    print_codes(node.right, code + "1")

if __name__ == "__main__":
    chars = ['a', 'b', 'c', 'd', 'e', 'f']
    freqs = [5, 9, 12, 13, 16, 45]
    heap = [Node(c, f) for c, f in zip(chars, freqs)]
    heapq.heapify(heap)
    while len(heap) > 1:
        l, r = heapq.heappop(heap), heapq.heappop(heap)
        merged = Node('$', l.freq + r.freq)
        merged.left, merged.right = l, r
        heapq.heappush(heap, merged)
    print_codes(heap[0])
