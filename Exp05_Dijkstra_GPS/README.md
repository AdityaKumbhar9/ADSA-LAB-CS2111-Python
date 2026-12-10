# Experiment 5 – Dijkstra’s Algorithm (Karad Route Navigation System)

**Course:** CS2110 – Advanced Data Structures and Algorithms  
**Lab:** ADSA Laboratory  
**Experiment Title:** Implementation of Dijkstra’s Algorithm for Single-Source Shortest Path  
**Language Used:** Python  
**Real-Time Scenario:** Shortest Route Navigation System across Karad Locations

## 👨‍💻 **Author & Academic Information**

**Author:** **Aditya Kiran Kumbhar**  
**PRN:** 26261002  
**Program:** First Year (Sem - I) M.Tech (Computer Science and Engineering)  
**Institution:** Government College of Engineering, Karad (GCEK)  
**University:** Shivaji University, Kolhapur  
**Academic Year:** 2026-2027

---

## Aim

To implement **Dijkstra’s Shortest Path Algorithm** in Python using an adjacency list and a min-heap priority queue (`heapq`) to compute the **shortest route and minimum travel cost** between a selected source and destination in a local road network.

---

## Real-Time Scenario — Karad Route Navigation System

Consider a **local road network in Karad** connecting 5 major landmarks:

- 🎓 **0 – GCOE Karad**  
- 🚌 **1 – Karad Bus Stand**  
- 🏪 **2 – Market Yard**  
- 🏘️ **3 – Malkapur**  
- 🚉 **4 – Karad Railway Station**  

Each **location** is modeled as a vertex in an undirected weighted graph, and each **road** between two locations is an edge with a positive distance/travel cost weight.

The **Navigation System** computes:

> *“Given a source landmark and a destination landmark, what is the shortest path sequence and minimum cumulative road cost?”*

---

## 🧱 Graph Model (Karad Sample Road Network)

### Locations (`NAMES`)

| Node | Location Name |
|------|---------------|
| `0` | GCOE Karad |
| `1` | Karad Bus Stand |
| `2` | Market Yard |
| `3` | Malkapur |
| `4` | Karad Railway Station |

### Bidirectional Road Connections (`ROADS`)

| Source | Destination | Road Segment | Weight / Cost |
|--------|-------------|--------------|---------------|
| `0` | `1` | GCOE Karad `<-->` Karad Bus Stand | `4` |
| `0` | `2` | GCOE Karad `<-->` Market Yard | `3` |
| `1` | `2` | Karad Bus Stand `<-->` Market Yard | `2` |
| `1` | `3` | Karad Bus Stand `<-->` Malkapur | `5` |
| `2` | `3` | Market Yard `<-->` Malkapur | `7` |
| `2` | `4` | Market Yard `<-->` Karad Railway Station | `6` |
| `3` | `4` | Malkapur `<-->` Karad Railway Station | `4` |

---

## 📂 Project Structure

```text
Exp5_Dijkstra_GPS/
├── dijkstra.py
└── README.md
```

---

## Features Implemented

| Feature | Description |
|---------|-------------|
| Karad Road Graph | Adjacency list representation with validation against negative weights |
| Interactive Source/Destination | User selects source (`0`–`4`, default `0`) and destination (`0`–`4`, default `4`) |
| Priority Queue Relaxation | Uses Python's `heapq` min-heap for greedy minimum-distance vertex extraction |
| Early Destination Stop | Terminates search immediately once the target destination node is finalized |
| Path Reconstruction | Backtracks via `previous[]` pointers to print visual route arrows (`->`) |
| Step-by-Step Logs | Displays visited vertices, neighbor edge relaxations, and distance updates |

---

## How to Run

From inside the `Exp5_Dijkstra_GPS` folder:

```bash
python dijkstra.py
```

*(Uses Python's built-in `heapq` module; no third-party dependencies required.)*

---

## Sample Run (GCOE Karad to Karad Railway Station)

### Input:
- Choose menu option: `1` (Find Shortest Route)
- Enter source node: `0` (`GCOE Karad`)
- Enter destination node: `4` (`Karad Railway Station`)

### Output:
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
Experiment   : 5 - Dijkstra's Shortest Path Algorithm
=================================================================

Enter your choice: 1

SELECT SOURCE AND DESTINATION
-----------------------------------------------------------------
Enter source node (0-4, default 0): 0
Enter destination node (0-4, default 4): 4

Selected source: GCOE Karad
Selected destination: Karad Railway Station

STARTING DIJKSTRA'S ALGORITHM
-----------------------------------------------------------------

STEP 1
Visiting: GCOE Karad
Current shortest distance: 0

Checking neighbour: Karad Bus Stand
Road cost: 4
Updated shortest distance: 4
Previous location: GCOE Karad

Checking neighbour: Market Yard
Road cost: 3
Updated shortest distance: 3
Previous location: GCOE Karad

STEP 2
Visiting: Market Yard
Current shortest distance: 3

Checking neighbour: Karad Bus Stand
Road cost: 2
No shorter route found.

Checking neighbour: Malkapur
Road cost: 7
Updated shortest distance: 10
Previous location: Market Yard

Checking neighbour: Karad Railway Station
Road cost: 6
Updated shortest distance: 9
Previous location: Market Yard

STEP 3
Visiting: Karad Bus Stand
Current shortest distance: 4

Checking neighbour: Malkapur
Road cost: 5
Updated shortest distance: 9
Previous location: Karad Bus Stand

STEP 4
Visiting: Malkapur
Current shortest distance: 9

Checking neighbour: Karad Railway Station
Road cost: 4
No shorter route found.

STEP 5
Visiting: Karad Railway Station
Current shortest distance: 9
Destination reached.

=================================================================
DIJKSTRA SHORTEST ROUTE RESULT
=================================================================

Source: GCOE Karad
Destination: Karad Railway Station

Shortest route:
GCOE Karad
   |
   v
Market Yard
   |
   v
Karad Railway Station

Route summary:
GCOE Karad -> Market Yard -> Karad Railway Station

Total demonstration distance/cost: 9
Total locations visited: 3
Total road connections: 2

Dijkstra's algorithm completed successfully.
```

---

## 🧠 Algorithm Summary

### Dijkstra’s Algorithm Steps
1. Initialize `distance[]` for all vertices to `float("inf")`, `previous[]` to `None`, and `distance[source] = 0`
2. Push `(0, source)` into the min-heap `priority_queue`
3. While `priority_queue` is non-empty:
   - Pop `(current_distance, current)` with the smallest cumulative distance
   - Skip if `visited[current]` is already `True`; otherwise mark `visited[current] = True`
   - Stop early if `current == destination`
   - For each unvisited `neighbour` with road `weight`, relax the edge:
     `if current_distance + weight < distance[neighbour]:` update `distance[neighbour]`, set `previous[neighbour] = current`, and push to heap
4. Reconstruct the optimal path by backtracking from `destination` to `source` via `previous[]`

### Time & Space Complexity
- **Time Complexity (Min-Heap + Adjacency List):** **O((V + E) log V)**
- **Space Complexity:** **O(V + E)**

---

## 📘 Conclusion

In this experiment, we:
- Modeled a **local Karad road navigation problem** as a weighted undirected graph
- Implemented **Dijkstra’s shortest path algorithm** in Python using `heapq`
- Reconstructed the optimal path (`GCOE Karad -> Market Yard -> Karad Railway Station`) with minimum total cost `9`
- Verified edge relaxation behavior and early stopping when reaching the destination node

---

## Author

**Aditya Kiran Kumbhar** (PRN: `26261002`)  
*Student, F.Y. M.Tech (Computer Science and Engineering)*  
**Government College of Engineering, Karad (GCEK)**  

**Subject:** CS2110 – Advanced Data Structures and Algorithms (ADSA)  
**Academic Year:** 2026-2027  
**Experiment:** ADSA Laboratory — Experiment 5
