# 📘 Experiment 4 — Kruskal’s Algorithm (Minimum Spanning Tree)

**Course:** CS2110 – Advanced Data Structures and Algorithms  
**Lab:** ADSA Laboratory  
**Experiment Title:** Implementation of Kruskal's Algorithm for Minimum Spanning Tree using Disjoint Set (Union-Find)  
**Language Used:** Python  
**Real-Time Scenario:** Karad Local Network Design (GCOE Karad & Surrounding Locations)

## 👨‍💻 **Author & Academic Information**

**Author:** **Aditya Kiran Kumbhar**  
**PRN:** 26261002  
**Program:** First Year (Sem - I) M.Tech (Computer Science and Engineering)  
**Institution:** Government College of Engineering, Karad (GCEK)  
**University:** Shivaji University, Kolhapur  
**Academic Year:** 2026-2027

---

## 📌 Aim

To implement **Kruskal’s Algorithm** in Python to find the **Minimum Spanning Tree (MST)** of a connected, undirected, weighted graph using:

- Ascending edge sorting (`sorted(..., key=lambda edge: edge[2])`)  
- **Disjoint Set (Union–Find)** with **Path Compression** and **Union by Rank**  
- Cycle detection (`ds.find(u) != ds.find(v)`)  
- Greedy edge selection strategy  

---

# 🌍 Real-Time Scenario — Karad Local Network Design

Consider connecting key locations around **Government College of Engineering, Karad (GCEK)** with optical fiber cables or utility links:

- **GCOE Karad**  
- **Karad Bus Stand**  
- **Market Yard**  
- **Malkapur**  
- **Karad Railway Station**  

Each location is represented as a **vertex**, and each potential link between two locations is an **edge** with a connection cost.

### 🎯 Objective
> Connect all 5 locations with the **minimum total cost**, ensuring **no cycles**, **no redundant links**, and **complete connectivity** across the network.

---

## 🏫 Sample Karad Network Mapping (Used in Code)

| Vertex | Location |
|--------|----------|
| `0` | GCOE Karad |
| `1` | Karad Bus Stand |
| `2` | Market Yard |
| `3` | Malkapur |
| `4` | Karad Railway Station |

### Available Network Edges (`EDGES`)

| Connection | Locations | Cost |
|-----------|-----------|------|
| `0 ↔ 1` | GCOE Karad `<-->` Karad Bus Stand | `4` |
| `0 ↔ 2` | GCOE Karad `<-->` Market Yard | `3` |
| `1 ↔ 2` | Karad Bus Stand `<-->` Market Yard | `2` |
| `1 ↔ 3` | Karad Bus Stand `<-->` Malkapur | `5` |
| `2 ↔ 3` | Market Yard `<-->` Malkapur | `7` |
| `2 ↔ 4` | Market Yard `<-->` Karad Railway Station | `6` |
| `3 ↔ 4` | Malkapur `<-->` Karad Railway Station | `4` |

---

# 🧠 Understanding Kruskal’s Algorithm

Kruskal’s Algorithm is a **Greedy MST algorithm** that processes edges globally from cheapest to most expensive.

### ✔ Steps:
1. Sort all edges in **ascending order of connection cost**  
2. Pick the **cheapest remaining edge** `(u, v, cost)`  
3. Check whether `u` and `v` belong to different components (`ds.find(u) != ds.find(v)`)  
4. If no cycle is formed, perform `ds.union(u, v)` and add the edge to the MST; otherwise skip it  
5. Stop early once the MST contains **`V - 1` edges** (`4` edges for `5` vertices)  

### ✔ Time Complexity:
- Sorting edges: **O(E log E)**  
- Disjoint Set operations (with Path Compression + Union by Rank): **O(E α(V)) ≈ O(E)**  
- Overall Complexity: **O(E log E)**  

---

# 🧱 Data Structures Used

### **DisjointSet Class (Union–Find)**
```python
class DisjointSet:
    def __init__(self, vertices):
        self.parent = list(range(vertices))
        self.rank = [0] * vertices

    def find(self, vertex):
        if self.parent[vertex] != vertex:
            self.parent[vertex] = self.find(self.parent[vertex])  # Path compression
        return self.parent[vertex]

    def union(self, u, v):
        root_u = self.find(u)
        root_v = self.find(v)
        if root_u == root_v:
            return False
        if self.rank[root_u] < self.rank[root_v]:
            self.parent[root_u] = root_v
        elif self.rank[root_u] > self.rank[root_v]:
            self.parent[root_v] = root_u
        else:
            self.parent[root_v] = root_u
            self.rank[root_u] += 1
        return True
```

---

# 📂 Project Structure

```text
Exp4_Kruskal_MST/
├── kruskal.py
└── README.md
```

---

# 🚀 Features Implemented

| Feature | Description |
|---------|-------------|
| Karad Sample Network | Preloaded 5-node, 7-edge local network (`CITIES` & `EDGES`) |
| Ascending Edge Sorting | Sorts all edges using Python's Timsort (`O(E log E)`) |
| Disjoint Set (Union–Find) | Implements both path compression and union by rank |
| Cycle Prevention | Detects and logs skipped edges that would form cycles |
| Early Termination | Halts immediately once `V - 1` edges are selected |
| Interactive CLI Menu | Allows viewing network topology or running Kruskal's algorithm |

---

# 💻 Sample Program Interaction

### **Edges Sorted in Ascending Order of Cost**
```text
Karad Bus Stand <--> Market Yard | Cost: 2
GCOE Karad <--> Market Yard | Cost: 3
GCOE Karad <--> Karad Bus Stand | Cost: 4
Malkapur <--> Karad Railway Station | Cost: 4
Karad Bus Stand <--> Malkapur | Cost: 5
Market Yard <--> Karad Railway Station | Cost: 6
Market Yard <--> Malkapur | Cost: 7
```

### **Edge Selection & Cycle Detection Process**
```text
STEP 1
Selected connection:
Karad Bus Stand <--> Market Yard
Connection cost: 2
Running total: 2

STEP 2
Selected connection:
GCOE Karad <--> Market Yard
Connection cost: 3
Running total: 5

Skipping connection:
GCOE Karad <--> Karad Bus Stand
Reason: Adding this edge would create a cycle.

STEP 3
Selected connection:
Malkapur <--> Karad Railway Station
Connection cost: 4
Running total: 9

STEP 4
Selected connection:
Karad Bus Stand <--> Malkapur
Connection cost: 5
Running total: 14
```

### **Final Minimum Spanning Tree Output**
```text
=================================================================
FINAL MINIMUM SPANNING TREE
=================================================================

Selected MST connections:
1 . Karad Bus Stand <--> Market Yard | Cost: 2
2 . GCOE Karad <--> Market Yard | Cost: 3
3 . Malkapur <--> Karad Railway Station | Cost: 4
4 . Karad Bus Stand <--> Malkapur | Cost: 5

Total MST cost: 14
Total vertices: 5
Total selected edges: 4

Kruskal's algorithm completed successfully.
```

---

# 🛠️ Execution Instructions

Run the Python script from inside the `Exp4_Kruskal_MST` folder:

```bash
python kruskal.py
```

*(Uses Python standard library only; no external dependencies required.)*

---

# 📘 Conclusion

In this experiment, we successfully:
- Modeled a **real-world local network in Karad** using weighted undirected graphs
- Implemented **Kruskal’s MST Algorithm** in Python with **Path Compression** and **Union by Rank**
- Observed step-by-step greedy selection and cycle rejection (`GCOE Karad <--> Karad Bus Stand` skipped)
- Obtained the **minimum total network cost of `14`**, matching the optimal result from Prim's algorithm in Experiment 3

---

# 👤 Author

**Aditya Kiran Kumbhar** (PRN: `26261002`)  
*Student, F.Y. M.Tech (Computer Science and Engineering)*  
**Government College of Engineering, Karad (GCEK)**  

**Subject:** CS2110 – Advanced Data Structures and Algorithms (ADSA)  
**Academic Year:** 2026-2027  
**Experiment:** ADSA Laboratory — Experiment 4
