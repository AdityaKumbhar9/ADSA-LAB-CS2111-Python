# **Experiment 15 — Parameterized Algorithm (k-Vertex Cover Problem)**

**Course:** CS2110 – Advanced Data Structures & Algorithms  
**Lab:** ADSA Laboratory  
**Experiment Title:** Implementation of Parameterized Algorithm using k-Vertex Cover (Bounded Search Tree)  
**Language Used:** Python  
**Application Example:** Minimum Vertex Cover Discovery & Exhaustive Solution Search

## 👨‍💻 **Author & Academic Information**

**Author:** **Aditya Kiran Kumbhar**  
**PRN:** 26261002  
**Program:** First Year (Sem - I) M.Tech (Computer Science and Engineering)  
**Institution:** Government College of Engineering, Karad (GCEK)  
**University:** Shivaji University, Kolhapur  
**Academic Year:** 2026-2027

---

## **Aim**

To implement a **Parameterized Algorithm** in Python for the **k-Vertex Cover problem** using a **Bounded Search Tree (Branching)** approach, determining whether an undirected graph admits a vertex cover of size at most `k` and enumerating valid covers.

---

# 📌 **Overview of Parameterized Algorithms**

Parameterized complexity measures running time in terms of both the **input size (`V + E`)** and a **structural parameter (`k`)**:

```text
Parameterized Running Time: O(2^k × (V + E))
```

While general Vertex Cover is **NP-Complete**, restricting the maximum cover budget `k` isolates the exponential factor strictly to `2^k`, making the problem fixed-parameter tractable (**FPT**) for small values of `k`.

---

# 🧱 **Algorithm Used — Bounded Search Tree Branching (`solve_recursive`)**

### Key Idea:
Every edge `(u, v)` in the graph must have **at least one endpoint** (`u` or `v`) in the vertex cover.

### Algorithm Steps:
1. **Base Case (Success):** If `edges` is empty, all edges are covered—record `sorted(chosen)` in `self.solutions`.
2. **Base Case (Failure):** If `k <= 0` while uncovered edges remain, prune this branch (`return False`).
3. **Branching:** Pick the first uncovered edge `(u, v) = edges[0]` and recursively branch into two subproblems:
   - **Branch 1:** Include `u` in `chosen`, remove all edges incident to `u`, and recurse with `k - 1`.
   - **Branch 2:** Include `v` in `chosen`, remove all edges incident to `v`, and recurse with `k - 1`.
4. **Verification (`verify_cover`):** Confirm that every edge `(u, v)` in the graph satisfies `u in selected or v in selected`.

---

# 📂 **Project Structure**

```text
Exp15_ParameterizedAlgorithm_VertexCover/
├── vertex_cover.py
└── README.md
```

---

# 🔍 **Default Graph Scenario (`VertexCover` in `vertex_cover.py`)**

- **Vertices (`self.vertices = 4`):** `[0, 1, 2, 3]`
- **Edges (`self.edges`):** `[(0, 1), (0, 2), (1, 2), (2, 3)]` (a triangle `0-1-2` with pendant edge `2-3`)
- **Parameter Budget (`self.k`):** `2`

```text
  0 --- 1
   \   /
     2 --- 3
```

---

# 🧪 **Features Implemented**

| Feature | Description |
|---------|-------------|
| Interactive Graph Editor | Add/remove vertices (with automatic index renumbering) and add/remove edges |
| Dynamic Parameter `k` | Update maximum allowed cover size `k` (`0` to `vertices`) |
| Single Solution Search | Finds the first valid vertex cover of size `<= k` (`find_all=False`) |
| Exhaustive Cover Search | Enumerates all valid vertex covers within budget `k` (`find_all=True`, Option `9`) |
| Cover Verification & Metrics | Verifies solution validity and reports total recursive search nodes explored |

---

# 💻 **How to Run**

From inside the `Exp15_ParameterizedAlgorithm_VertexCover` folder:

```bash
python vertex_cover.py
```

*(Uses Python standard library only; no external dependencies required.)*

---

# 🧪 **Sample Output (Menu Option 7 & Option 9 with `k = 2`)**

### **Detailed Bounded Search Tree (Option 7 — First Valid Solution):**
```text
=================================================================
GOVERNMENT COLLEGE OF ENGINEERING, KARAD
EXPERIMENT 15: PARAMETERIZED VERTEX COVER
BOUNDED SEARCH TREE ALGORITHM
=================================================================

============================================================
PARAMETERIZED VERTEX COVER
BOUNDED SEARCH TREE
============================================================
Vertices: [0, 1, 2, 3]
Edges: [(0, 1), (0, 2), (1, 2), (2, 3)]
Maximum cover size k: 2
 Search state: Remaining edges = [(0, 1), (0, 2), (1, 2), (2, 3)] | Remaining k = 2 | Chosen = []
 Choose uncovered edge 0 -- 1
 Include vertex 0
 Remove incident edges: [(1, 2), (2, 3)]
   Search state: Remaining edges = [(1, 2), (2, 3)] | Remaining k = 1 | Chosen = [0]
   Choose uncovered edge 1 -- 2
   Include vertex 1
   Remove incident edges: [(2, 3)]
     Search state: Remaining edges = [(2, 3)] | Remaining k = 0 | Chosen = [0, 1]
     No budget left. This branch fails.
   Include vertex 2
   Remove incident edges: []
     Search state: Remaining edges = [] | Remaining k = 0 | Chosen = [0, 2]
     All edges covered. Solution: [0, 2]

============================================================
VERTEX COVER RESULTS
============================================================

Total solutions found: 1
Solution 1: [0, 2] | Size: 2
Verification: VALID

Smallest cover found: [0, 2]
Minimum size among found solutions: 2

Search statistics:
Recursive search nodes explored: 5

Complexity:
Time: O(2^k * (V + E))
Space: O(k) recursion depth, excluding graph storage
============================================================
```

### **Find All Vertex Covers Within `k = 2` (Option 9):**
- **Solution 1:** `[0, 2]` (Size `2`, `VALID`)
- **Solution 2:** `[1, 2]` (Size `2`, `VALID`)

---

# 📘 **Conclusion**

This experiment demonstrates:
- Implementation of the **Parameterized k-Vertex Cover** algorithm in Python (`VertexCover`) using a bounded search tree
- Branching on uncovered edges `(u, v)` to achieve **O(2ᵏ · (V + E))** fixed-parameter tractable execution
- Finding valid vertex covers **`[0, 2]`** and **`[1, 2]`** of size `k = 2` for the default 4-vertex graph `[(0, 1), (0, 2), (1, 2), (2, 3)]`

---

# **Author**

**Aditya Kiran Kumbhar** (PRN: `26261002`)  
*Student, F.Y. M.Tech (Computer Science & Engineering)*  
**Government College of Engineering, Karad (GCEK)**  

**Subject:** CS2110 – Advanced Data Structures and Algorithms (ADSA)  
**Academic Year:** 2026-2027  
**Experiment:** ADSA Laboratory — Experiment 15 (Parameterized Algorithm)
