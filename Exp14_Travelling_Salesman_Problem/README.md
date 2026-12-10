# Experiment 14 — Travelling Salesman Problem (Held–Karp Dynamic Programming)

**Course:** CS2110 – Advanced Data Structures & Algorithms  
**Lab:** ADSA Laboratory  
**Experiment Title:** Implementation of Travelling Salesman Problem (TSP) using Held–Karp Dynamic Programming  
**Language Used:** Python  
**Application Example:** Optimal Round-Trip Route Planning across Karad Locations

## 👨‍💻 **Author & Academic Information**

**Author:** **Aditya Kiran Kumbhar**  
**PRN:** 26261002  
**Program:** First Year (Sem - I) M.Tech (Computer Science and Engineering)  
**Institution:** Government College of Engineering, Karad (GCEK)  
**University:** Shivaji University, Kolhapur  
**Academic Year:** 2026-2027

---

## **Aim**

To implement the **Travelling Salesman Problem (TSP)** in Python using the **Held–Karp Dynamic Programming (Bitmask DP)** algorithm to find the **minimum-cost Hamiltonian cycle** that visits every city exactly once and returns to the starting city.

---

## **Overview of TSP & Held–Karp Algorithm**

Given `n` cities and a symmetric distance/cost matrix `DIST`, the **Travelling Salesman Problem** seeks a closed tour of minimum total cost visiting all `n` cities once.

While naive brute-force permutation enumeration takes **O(n!)** time, the **Held–Karp Dynamic Programming** algorithm uses bitmasks to represent subsets of visited cities, reducing time complexity to **O(n² · 2ⁿ)**.

### 🛠️ **Held–Karp Bitmask DP Formulation**
- **State:** `dp[(mask, end)] = (minimum_cost, previous_city)`
  - `mask`: `n`-bit integer where bit `i` is `1` if city `i` has been visited
  - `end`: the last city visited in subset `mask`
- **Base Case:** `dp[(1 << start, start)] = (0, None)`
- **Transition:** For every reachable `(mask, end)` and every unvisited city `nxt` (`not (mask & (1 << nxt))`):
  ```python
  new_mask = mask | (1 << nxt)
  candidate = current_cost + self.dist[end][nxt]
  ```
- **Tour Closure:** Minimize `dp[(full_mask, end)][0] + dist[end][start]` over all `end != start`, then backtrack via stored `previous_city` pointers.

### **Complexity Analysis:**
- **Time Complexity:** **O(n² · 2ⁿ)**
- **Space Complexity:** **O(n · 2ⁿ)**

---

## 🏙️ **Sample Network (Karad Cities & Distance Matrix in `tsp.py`)**

### **Cities (`CITIES`)**

| City ID | Location Name |
|---------|---------------|
| `0` | `GCOE Karad` |
| `1` | `Karad Bus Stand` |
| `2` | `Market Yard` |
| `3` | `Malkapur` |

### **Distance / Cost Matrix (`DIST`)**

| ID | City | `GCOE Karad` | `Karad Bus Stand` | `Market Yard` | `Malkapur` |
|----|------|--------------|-------------------|---------------|------------|
| `0` | `GCOE Karad` | `0` | `10` | `15` | `20` |
| `1` | `Karad Bus Stand` | `10` | `0` | `35` | `25` |
| `2` | `Market Yard` | `15` | `35` | `0` | `30` |
| `3` | `Malkapur` | `20` | `25` | `30` | `0` |

---

## 📂 **Project Structure**

```text
Exp14_TSP/
├── tsp.py
└── README.md
```

---

## **Features Implemented**

| Feature | Description |
|---------|-------------|
| Karad Sample Network | Preloaded 4-location symmetric distance matrix (`CITIES` & `DIST`) |
| Dynamic City Management | Add cities (up to 15), rename cities, or update symmetric distances |
| Configurable Start City | Choose any city ID (`0` to `n - 1`) as the origin/return hub |
| Bitmask DP Solver | Computes exact optimal TSP tour using Held–Karp DP (`solve`) |
| DP State Inspector | Displays all `(mask, end)` bitmask DP states and costs (Option `8`) |

---

## **How to Run**

From inside the `Exp14_TSP` folder:

```bash
python tsp.py
```

*(Uses Python's built-in `math` module; no external dependencies required.)*

---

## 🧪 **Sample Output (Menu Option 6 — Run Detailed Held–Karp Algorithm)**

```text
=================================================================
GOVERNMENT COLLEGE OF ENGINEERING, KARAD
EXPERIMENT 14: TRAVELLING SALESMAN PROBLEM
HELD-KARP DYNAMIC PROGRAMMING
=================================================================

=================================================================
HELD-KARP DYNAMIC PROGRAMMING
=================================================================
Number of cities: 4
Starting city: GCOE Karad

DP STATE:
dp[(mask, end)] = (minimum cost, previous city)
...
RETURN TO STARTING CITY
--------------------------------------------------
Return from Karad Bus Stand to GCOE Karad : 80
Return from Market Yard to GCOE Karad : 80
Return from Malkapur to GCOE Karad : 95

=================================================================
OPTIMAL TRAVELLING SALESMAN TOUR
=================================================================

Best route:
GCOE Karad -> Karad Bus Stand -> Malkapur -> Market Yard -> GCOE Karad

Route details:
GCOE Karad -> Karad Bus Stand : 10
Karad Bus Stand -> Malkapur : 25
Malkapur -> Market Yard : 30
Market Yard -> GCOE Karad : 15

Minimum tour cost: 80

Algorithm complexity:
Time  : O(n^2 * 2^n)
Space : O(n * 2^n)
=================================================================
```

---

## **Conclusion**

This experiment demonstrates:
- Implementation of **Held–Karp Bitmask Dynamic Programming** in Python (`TravellingSalesman`)
- Exact optimization of the **Travelling Salesman Problem** across Karad locations (`GCOE Karad`, `Karad Bus Stand`, `Market Yard`, `Malkapur`)
- Finding the optimal round-trip tour `GCOE Karad -> Karad Bus Stand -> Malkapur -> Market Yard -> GCOE Karad` with **Minimum Tour Cost = 80**

---

## **Author**

**Aditya Kiran Kumbhar** (PRN: `26261002`)  
*Student, F.Y. M.Tech (Computer Science & Engineering)*  
**Government College of Engineering, Karad (GCEK)**  

**Subject:** CS2110 – Advanced Data Structures and Algorithms (ADSA)  
**Academic Year:** 2026-2027  
**Experiment:** ADSA Laboratory — Experiment 14 (Travelling Salesman Problem)
