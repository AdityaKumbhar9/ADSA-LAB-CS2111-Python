# **Experiment 3 — Prim's Algorithm for Karad Local Network Optimization**

**Course:** CS2110 – Advanced Data Structures and Algorithms  
**Lab:** ADSA Laboratory  
**Experiment Title:** Implementation of Prim's Minimum Spanning Tree Algorithm using Priority Queue (Min-Heap)  
**Language Used:** Python  
**Application Example:** Local Infrastructure Network Design for Karad Locations  

## 👨‍💻 **Author & Academic Information**

**Author:** **Aditya Kiran Kumbhar**  
**PRN:** 26261002  
**Program:** First Year (Sem - I) M.Tech (Computer Science and Engineering)  
**Institution:** Government College of Engineering, Karad (GCEK)  
**University:** Shivaji University, Kolhapur  
**Academic Year:** 2026-2027

---

## **Aim & Objectives**

### **Primary Aim:**
To implement **Prim's Minimum Spanning Tree (MST)** algorithm in Python using an adjacency list and a binary min-heap (`heapq`) to find the minimum-cost network connecting key locations in Karad.

### **Specific Objectives:**
1. **Model** a weighted undirected local network graph using adjacency lists
2. **Implement** Prim's greedy MST algorithm using Python's `heapq` priority queue
3. **Trace** step-by-step vertex visits, neighbor evaluations, and running total cost
4. **Allow** dynamic selection of the starting root vertex (`0` to `4`)
5. **Verify** full graph connectivity (`len(selected_edges) == vertices - 1`)

---

## **Theoretical Foundation**

### **Prim's Algorithm Overview**
Prim's algorithm is a **greedy algorithm** that constructs a Minimum Spanning Tree incrementally. Starting from a user-chosen root vertex, it repeatedly extracts the minimum-weight edge connecting a visited vertex in the growing tree to an unvisited vertex outside the tree.

### **Mathematical Formulation:**
Given a connected, undirected graph $G = (V, E)$ with edge cost function $w: E \to \mathbb{R}^+$, Prim's algorithm finds a spanning tree $T = (V, E')$ with $|E'| = |V| - 1$ such that:
```text
∑ w(e) is minimized for all e ∈ E'
```

### **Time & Space Complexity:**
- **Using Binary Min-Heap (`heapq`) + Adjacency List:** **O((V + E) log V)** (or **O(E log V)** for connected graphs)
- **Space Complexity:** **O(V + E)** for adjacency list, `visited` array, and heap entries

---

## 🧱 **Graph Model (Karad Local Sample Network)**

The program models **5 key locations** in Karad (`CITIES`) and **7 bidirectional links** (`EDGES`):

### **Vertices (`CITIES`)**
| Vertex Index | Location Name |
|--------------|---------------|
| `0` | GCOE Karad |
| `1` | Karad Bus Stand |
| `2` | Market Yard |
| `3` | Malkapur |
| `4` | Karad Railway Station |

### **Available Connections (`EDGES`)**
| Source | Destination | Connection | Cost |
|--------|-------------|------------|------|
| `0` | `1` | GCOE Karad `<-->` Karad Bus Stand | `4` |
| `0` | `2` | GCOE Karad `<-->` Market Yard | `3` |
| `1` | `2` | Karad Bus Stand `<-->` Market Yard | `2` |
| `1` | `3` | Karad Bus Stand `<-->` Malkapur | `5` |
| `2` | `3` | Market Yard `<-->` Malkapur | `7` |
| `2` | `4` | Market Yard `<-->` Karad Railway Station | `6` |
| `3` | `4` | Malkapur `<-->` Karad Railway Station | `4` |

---

## 🏗️ **System Architecture & Implementation**

### **Project Structure**
```text
Exp3_Prims_SmartCityNetwork/
├── prims.py               # Adjacency list graph builder, Prim's MST & CLI menu
└── README.md              # This documentation
```

### **Core Implementation (`prims.py`)**
```python
def prim_mst(graph, start):
    vertices = len(graph)
    visited = [False] * vertices
    # Heap stores: (cost, current_vertex, parent_vertex)
    priority_queue = [(0, start, -1)]
    selected_edges = []
    total_cost = 0

    while priority_queue and len(selected_edges) < vertices - 1:
        cost, current, parent = heapq.heappop(priority_queue)
        if visited[current]:
            continue
        visited[current] = True
        if parent != -1:
            total_cost += cost
            selected_edges.append((parent, current, cost))
        for edge_cost, neighbour in graph[current]:
            if not visited[neighbour]:
                heapq.heappush(priority_queue, (edge_cost, neighbour, current))
```

---

## 🚀 **Features**

1. **Adjacency List Construction (`create_graph`)** – Validates vertex bounds and rejects negative edge weights.
2. **Custom Start Vertex Selection** – Prompts the user for a starting node (`0`–`4`, defaulting to `0` — `GCOE Karad`).
3. **Priority Queue (`heapq`) Optimization** – Efficiently pops the lowest-cost frontier edge at each step.
4. **Step-by-Step Console Trace** – Displays visited nodes, skipped stale heap entries, neighbor inspections, and running cost.
5. **Disconnected Graph Detection** – Verifies `len(selected_edges) == vertices - 1` before reporting the final MST.

---

## 🖥️ **Sample Execution & Output**

### **Running with Default Starting Vertex `0` (`GCOE Karad`):**
```text
=================================================================
       GOVERNMENT COLLEGE OF ENGINEERING, KARAD
=================================================================
Student Name : Aditya Kiran Kumbhar
PRN          : 26261002
Department   : Computer Science and Engineering
Programme    : M. Tech.
Year         : First Year
Semester     : I
Subject      : Advanced Data Structures and Algorithms
Subject Code : CS2110
Experiment   : 3 - Prim's Minimum Spanning Tree
=================================================================

Enter your choice: 1
Enter starting vertex (0-4, default 0): 0

STARTING PRIM'S ALGORITHM
-----------------------------------------------------------------

Starting vertex: GCOE Karad

Checking neighbouring vertices:
  Neighbour: Karad Bus Stand | Cost: 4
  Neighbour: Market Yard | Cost: 3

STEP 1
Selected connection:
GCOE Karad -> Market Yard
Connection cost: 3
Running total: 3

Checking neighbouring vertices:
  Neighbour: Karad Bus Stand | Cost: 2
  Neighbour: Malkapur | Cost: 7
  Neighbour: Karad Railway Station | Cost: 6

STEP 2
Selected connection:
Market Yard -> Karad Bus Stand
Connection cost: 2
Running total: 5
...
STEP 3
Selected connection:
Karad Bus Stand -> Malkapur
Connection cost: 5
Running total: 10

STEP 4
Selected connection:
Malkapur -> Karad Railway Station
Connection cost: 4
Running total: 14

=================================================================
FINAL MINIMUM SPANNING TREE
=================================================================

Selected MST connections:
1 . GCOE Karad <--> Market Yard | Cost: 3
2 . Market Yard <--> Karad Bus Stand | Cost: 2
3 . Karad Bus Stand <--> Malkapur | Cost: 5
4 . Malkapur <--> Karad Railway Station | Cost: 4

Total MST cost: 14
Total vertices: 5
Total selected edges: 4

Prim's algorithm completed successfully.
```

---

## 🔧 **Execution Instructions**

### **Requirements**
- **Python Version:** Python 3.8+
- **Libraries:** Built-in `heapq` and `sys` modules only

### **Run Command**
```bash
python prims.py
```

---

## 🏆 **Conclusion**

This experiment successfully demonstrates the implementation of **Prim's Minimum Spanning Tree algorithm** in Python using a min-heap priority queue:
- Connects all **5 Karad locations** using **4 optimal edges** instead of all 7 available links.
- Reduces total network connection cost from **31** (sum of all edges) down to the optimal MST cost of **14**.
- Confirms that regardless of which starting vertex (`0` to `4`) is chosen, Prim's algorithm always converges to the minimum total spanning tree cost of **14**.

---

## 👨‍💻 **Author & Academic Information**

**Author:** **Aditya Kiran Kumbhar**  
**PRN:** 26261002  
**Program:** First Year (Sem - I) M.Tech (Computer Science and Engineering)  
**Institution:** Government College of Engineering, Karad (GCEK)  
**University:** Shivaji University, Kolhapur  
**Academic Year:** 2026-2027  
**Course:** CS2110 – Advanced Data Structures and Algorithms  
**Experiment:** ADSA Laboratory — Experiment 3
