# **Experiment 9 — 0/1 Knapsack Problem (Dynamic Programming Approach)**

**Course:** CS2110 – Advanced Data Structures & Algorithms  
**Lab:** ADSA Laboratory  
**Experiment Title:** Implementation of 0/1 Knapsack using Dynamic Programming with Table Visualization & Backtracking  
**Language Used:** Python  
**Real-Time Scenario:** Backpack / Kit Capacity Optimization (`Laptop`, `Books`, `Toolkit`, `Water Bottle`)

## 👨‍💻 **Author & Academic Information**

**Author:** **Aditya Kiran Kumbhar**  
**PRN:** 26261002  
**Program:** First Year (Sem - I) M.Tech (Computer Science and Engineering)  
**Institution:** Government College of Engineering, Karad (GCEK)  
**University:** Shivaji University, Kolhapur  
**Academic Year:** 2026-2027

---

# **Real-Time Scenario — Backpack Item Selection Optimization**

When packing a bag with a strict **maximum weight capacity (`5` units)**, each candidate item has a specific **weight** and **utility value**:

| Item Name | Weight | Value |
|-----------|--------|-------|
| `Laptop` | `3` | `4` |
| `Books` | `2` | `3` |
| `Toolkit` | `4` | `5` |
| `Water Bottle` | `1` | `2` |

### ✔ Objective:

> Select the **optimal subset of items** that maximizes **total value** without exceeding the **knapsack capacity (`5`)**, where each item can either be **included (`1`)** or **excluded (`0`)**.

---

# **Aim**

To implement an interactive, object-oriented **0/1 Knapsack** solver in Python using **Dynamic Programming** that:
- Constructs and prints the step-by-step DP table `dp[i][w]`
- Performs **backtracking** to identify the exact selected items
- Supports dynamic item management (add, edit, delete) and capacity updates

---

# **Dynamic Programming Solution**

We build a 2D table `dp` of dimensions `(n + 1) × (capacity + 1)` where:

```text
dp[i][w] = maximum value achievable using the first i items within weight limit w
```

### Recurrence Formula:

```python
if weight <= w:
    dp[i][w] = max(dp[i - 1][w], value + dp[i - 1][w - weight])
else:
    dp[i][w] = dp[i - 1][w]
```

### Time & Space Complexity:
- **Time Complexity:** **O(n × W)** where `n` is the number of items and `W` is the knapsack capacity
- **Space Complexity:** **O(n × W)** for the full DP table required for backtracking

---

# **Project Structure**

```text
Exp9_Knapsack/
├── knapsack.py
└── README.md
```

---

# **Default Dataset (`DEFAULT_ITEMS` & `DEFAULT_CAPACITY` in `knapsack.py`)**

### Available Items (`DEFAULT_ITEMS`):

| No. | Item Name | Weight | Value |
|-----|-----------|--------|-------|
| `0` | `Laptop` | `3` | `4` |
| `1` | `Books` | `2` | `3` |
| `2` | `Toolkit` | `4` | `5` |
| `3` | `Water Bottle` | `1` | `2` |

### Knapsack Capacity (`DEFAULT_CAPACITY`):
```text
5
```

---

# 💻 **How to Run**

From inside the `Exp9_Knapsack` folder:

```bash
python knapsack.py
```

*(Uses Python standard library only; no external dependencies required.)*

---

# **Sample Output (Menu Option 2 — Run 0/1 Knapsack Algorithm)**

```text
==============================================================================
GOVERNMENT COLLEGE OF ENGINEERING, KARAD
==============================================================================
Student Name : Aditya Kiran Kumbhar
PRN          : 26261002
Programme    : M. Tech. Computer Science and Engineering
Semester     : I
Subject Code : CS2110
Experiment   : 9 - 0/1 Knapsack using Dynamic Programming
==============================================================================

==============================================================================
FINAL KNAPSACK RESULTS
==============================================================================

KNAPSACK CAPACITY: 5

SELECTED ITEMS
------------------------------------------------------------------------------
Item                     Weight         Value          
Laptop                   3              4              
Books                    2              3              

TOTAL WEIGHT: 5
MAXIMUM TOTAL VALUE: 7
REMAINING CAPACITY: 0

VERIFICATION
------------------------------------------------------------------------------
Capacity constraint satisfied.
Selected item values verified.
0/1 Knapsack solution calculated successfully.

DYNAMIC PROGRAMMING TABLE
------------------------------------------------------------------------------
Item                       0     1     2     3     4     5
------------------------------------------------------------------------------
No Item                    0     0     0     0     0     0
Laptop                     0     0     0     4     4     4
Books                      0     0     3     4     4     7
Toolkit                    0     0     3     4     5     7
Water Bottle               0     2     3     5     6     7
------------------------------------------------------------------------------

Algorithm execution completed successfully.
```

### ✔ Interpretation:
- Selecting **Laptop** (`Weight = 3, Value = 4`) + **Books** (`Weight = 2, Value = 3`) uses all `5` units of capacity and achieves the maximum possible value of **`7`** (outperforming `Toolkit + Water Bottle` which also weighs `5` with value `7`—or any single-item choice).

---

# **Conclusion**

In this experiment, we:
- Designed an object-oriented `Knapsack` class in Python with input validation and dynamic item/capacity editing
- Computed the **0/1 Knapsack DP table** step-by-step for capacity `5`
- Reconstructed the optimal selection (**Laptop** and **Books**) via **backtracking** to achieve **Maximum Total Value = 7** with **Total Weight = 5**

---

# **Author**

**Aditya Kiran Kumbhar** (PRN: `26261002`)  
*Student, F.Y. M.Tech (Computer Science and Engineering)*  
**Government College of Engineering, Karad (GCEK)**  

**Subject:** CS2110 – Advanced Data Structures and Algorithms (ADSA)  
**Academic Year:** 2026-2027  
**Experiment:** ADSA Laboratory — 0/1 Knapsack Problem (Experiment 9)
