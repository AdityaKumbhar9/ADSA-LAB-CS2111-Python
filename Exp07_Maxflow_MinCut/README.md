# Experiment 7 — Edmonds–Karp Maximum Flow & Minimum Cut Theorem

**Course:** CS2110 – Advanced Data Structures & Algorithms  
**Lab:** ADSA Laboratory  
**Experiment Title:** Implementation of Edmonds–Karp Algorithm (BFS-Based Ford–Fulkerson) to Demonstrate the Max-Flow Min-Cut Theorem  
**Language Used:** Python  
**Real-Time Scenario:** Six-Node Directed Flow Network Optimization

## 👨‍💻 **Author & Academic Information**

**Author:** **Aditya Kiran Kumbhar**  
**PRN:** 26261002  
**Program:** First Year (Sem - I) M.Tech (Computer Science and Engineering)  
**Institution:** Government College of Engineering, Karad (GCEK)  
**University:** Shivaji University, Kolhapur  
**Academic Year:** 2026-2027

---

# Real-Time Application — Directed Flow Network Optimization

Consider a **6-node directed distribution network** where resources flow from a single **Source (`Node 0`)** through intermediate junctions (`Nodes 1, 2, 3, 4`) to a **Sink (`Node 5`)**, with each directed link constrained by a maximum capacity `CAP[u][v]`.

The goal:

> 🧭 **Compute the maximum flow that can be routed from Source (`0`) to Sink (`5`) and verify that it equals the Minimum Cut capacity separating the reachable and unreachable vertex partitions.**

According to the **Max-Flow Min-Cut Theorem**:

> Maximum flow from source `s` to sink `t` = **Minimum total capacity of forward edges crossing from the `s`-reachable set to the `t`-side set.**

---

# Problem Model

- **Vertices (`N = 6`)**: Nodes `0` through `5`, with `SOURCE = 0` and `SINK = 5`
- **Directed Edges (`CAP[u][v]`)**: Non-negative link capacities stored in a `6 × 6` capacity matrix
- **Residual Graph (`residual[u][v]`)**: Tracks remaining forward capacity (`residual[u][v] -= bottleneck`) and reverse flow cancellation capacity (`residual[v][u] += bottleneck`)

---

# Aim

To implement the **Edmonds–Karp Algorithm** in Python using Breadth-First Search (`collections.deque`) to:
- Find shortest augmenting paths in the residual graph
- Compute the **Maximum Flow** from `SOURCE = 0` to `SINK = 5`
- Identify the **Source-side** and **Sink-side** partitions along with **Minimum Cut** edges
- Verify the **Max-Flow Min-Cut Theorem** (`Maximum Flow == Minimum Cut Capacity`)

---

# Project Structure

```text
Exp7_Maxflow_MinCut/
├── maxflow_mincut.py
└── README.md
```

---

# 🧠 Max-Flow Min-Cut Theorem & Edmonds–Karp Overview

### Algorithm Steps (`edmonds_karp()`):
1. Copy the initial capacity matrix `CAP` into `residual` and initialize `max_flow = 0`.
2. Run **BFS (`bfs()`)** from `SOURCE = 0` to `SINK = 5` over edges with `residual[u][v] > 0`.
3. If an augmenting path is found, backtrack via `parent[]` to compute `bottleneck = min(residual[u][v])` along the path.
4. Update forward and reverse residual capacities and add `bottleneck` to `max_flow`.
5. Repeat until BFS finds no augmenting path to `SINK`.
6. Use the final BFS `reachable[]` array to partition vertices into `source_side` and `sink_side`, collect all original edges `(u, v)` with `CAP[u][v] > 0` crossing from `source_side` to `sink_side`, and verify `max_flow == cut_capacity`.

### Time & Space Complexity:
- **Time Complexity:** **O(V × E²)**
- **Space Complexity:** **O(V²)** for the `6 × 6` capacity and residual matrices

---

# Network Specification (`CAP` Matrix in `maxflow_mincut.py`)

### Capacity Matrix (`N = 6`, `SOURCE = 0`, `SINK = 5`):

```text
     0   1   2   3   4   5
0 [  0, 16, 13,  0,  0,  0 ]
1 [  0,  0, 10, 12,  0,  0 ]
2 [  0,  4,  0,  0, 14,  0 ]
3 [  0,  0,  9,  0,  0, 20 ]
4 [  0,  0,  0,  7,  0,  4 ]
5 [  0,  0,  0,  0,  0,  0 ]
```

### Directed Connections:

| Edge (`u -> v`) | Capacity |
|-----------------|----------|
| `Node 0 -> Node 1` | `16` |
| `Node 0 -> Node 2` | `13` |
| `Node 1 -> Node 2` | `10` |
| `Node 1 -> Node 3` | `12` |
| `Node 2 -> Node 1` | `4` |
| `Node 2 -> Node 4` | `14` |
| `3 -> Node 2` | `9` |
| `Node 3 -> Node 5` | `20` |
| `Node 4 -> Node 3` | `7` |
| `Node 4 -> Node 5` | `4` |

---

# 💻 How to Run

From inside the `Exp7_Maxflow_MinCut` folder:

```bash
python maxflow_mincut.py
```

*(Uses Python's built-in `collections.deque`; no external packages required.)*

---

# 🧪 Sample Output (Menu Option 2 — Run Edmonds–Karp Algorithm)

```text
======================================================================
       GOVERNMENT COLLEGE OF ENGINEERING, KARAD
======================================================================
Student Name : Aditya Kiran Kumbhar
PRN          : 26261002
Department   : Computer Science and Engineering
Programme    : M. Tech.
Year         : First Year
Semester     : I
Subject      : Advanced Data Structures and Algorithms
Subject Code : CS2110
Experiment   : 7 - Edmonds-Karp Maximum Flow and Minimum Cut
======================================================================

----------------------------------------------------------------------
AUGMENTING PATH 1
Path: 0 -> 1 -> 3 -> 5
Bottleneck Capacity: 12
Flow after step 1 = 12

----------------------------------------------------------------------
AUGMENTING PATH 2
Path: 0 -> 2 -> 4 -> 3 -> 5
Bottleneck Capacity: 7
Flow after step 2 = 19

----------------------------------------------------------------------
AUGMENTING PATH 3
Path: 0 -> 2 -> 4 -> 5
Bottleneck Capacity: 4
Flow after step 3 = 23

======================================================================
MAXIMUM FLOW AND MINIMUM CUT RESULT
======================================================================

MAXIMUM FLOW = 23

SOURCE SIDE OF MINIMUM CUT:
[0, 1, 2, 4]

SINK SIDE OF MINIMUM CUT:
[3, 5]

MINIMUM CUT EDGES:
1 -> 3 | Capacity: 12
4 -> 3 | Capacity: 7
4 -> 5 | Capacity: 4

MINIMUM CUT CAPACITY = 23

VERIFICATION:
Maximum Flow = Minimum Cut Capacity
Max-flow min-cut theorem verified successfully.

Edmonds-Karp algorithm completed successfully.
```

---

# 📘 Conclusion

In this experiment, we:
- Implemented the **Edmonds–Karp algorithm** in Python using BFS over a residual capacity matrix
- Discovered three shortest augmenting paths (`0 -> 1 -> 3 -> 5` with flow `12`, `0 -> 2 -> 4 -> 3 -> 5` with flow `7`, and `0 -> 2 -> 4 -> 5` with flow `4`)
- Partitioned the graph into `Source Side = [0, 1, 2, 4]` and `Sink Side = [3, 5]`
- Verified the **Max-Flow Min-Cut Theorem** with **Maximum Flow = 23** and **Minimum Cut Capacity = 23** (`12 + 7 + 4`)

---

# Author

**Aditya Kiran Kumbhar** (PRN: `26261002`)  
*Student, F.Y. M.Tech (Computer Science and Engineering)*  
**Government College of Engineering, Karad (GCEK)**  

**Subject:** CS2110 – Advanced Data Structures and Algorithms (ADSA)  
**Academic Year:** 2026-2027  
**Experiment:** ADSA Laboratory — Experiment 7 (Edmonds–Karp Maximum Flow & Minimum Cut)
