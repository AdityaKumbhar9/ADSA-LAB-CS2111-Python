# Experiment 6 — Bellman–Ford Algorithm (Currency Exchange Arbitrage Detection)

**Course:** CS2110 – Advanced Data Structures & Algorithms  
**Lab:** ADSA Laboratory  
**Experiment Title:** Currency Exchange Arbitrage Detection using Bellman–Ford Algorithm  
**Language Used:** Python  
**Real-Time Application:** Foreign Exchange (Forex) Arbitrage Detection (`INR`, `USD`, `EUR`)

## 👨‍💻 **Author & Academic Information**

**Author:** **Aditya Kiran Kumbhar**  
**PRN:** 26261002  
**Program:** First Year (Sem - I) M.Tech (Computer Science and Engineering)  
**Institution:** Government College of Engineering, Karad (GCEK)  
**University:** Shivaji University, Kolhapur  
**Academic Year:** 2026-2027

---

# Real-Time Scenario — Currency Arbitrage in Foreign Exchange (Forex) Market

In foreign exchange markets, currency conversion rates fluctuate across trading pairs:

- `1 INR` → `0.012 USD`  
- `1 USD` → `0.92 EUR`  
- `1 EUR` → `92.0 INR`  

When exchanging currencies in a **closed cycle**, the cumulative product of exchange rates can exceed `1.0`, yielding more currency than initially held:

> **Multiplicative Gain:** `0.012 × 0.92 × 92.0 = 1.01568` (`> 1.0`, a **1.568%** arbitrage gain)

### ✔ Why Bellman–Ford Algorithm?

Exchange rates combine multiplicatively (`rate₁ × rate₂ × ... × rateₖ`), whereas shortest-path algorithms operate on **additive edge weights**. Taking the negative natural logarithm transforms multiplication into addition:

```text
weight = -math.log(rate)
```

- A profitable arbitrage loop satisfies `rate₁ × rate₂ × ... × rateₖ > 1`
- Applying `-log` yields `-log(rate₁) + -log(rate₂) + ... + -log(rateₖ) < 0`
- Therefore, a **negative-weight cycle** in the transformed graph directly corresponds to a **currency arbitrage cycle**

**Bellman–Ford Algorithm** is ideal because:
- ✔ Supports negative edge weights (`-math.log(rate) < 0` whenever `rate > 1`)
- ✔ Relaxes all edges `V - 1` times with early termination when distances stabilize
- ✔ Detects reachable negative cycles on the `V`-th relaxation pass and reconstructs the cycle

---

# Aim

To implement **Bellman–Ford Algorithm** in Python to:
1. Transform directed currency exchange rates into additive graph edge weights using `-math.log(rate)`.
2. Relax all edges across `V - 1` passes and detect **negative-weight cycles** representing potential currency arbitrage opportunities.

---

# Graph Model (Financial Interpretation)

- **Currencies (`CURRENCIES`)** = Graph Vertices (`INR`, `USD`, `EUR`)
- **Exchange Rates (`RATES`)** = Directed Edges `(u, v)`
- **Edge Weight** = `-math.log(rate)`

If any cycle has a total sum of `-math.log(rate)` weights less than `0`, a **negative-weight cycle (arbitrage loop)** exists.

---

# Project Structure

```text
Exp6_BellmanFord_Arbitrage/
├── bellman_ford.py
└── README.md
```

---

# Features of the Program

| Feature | Description |
|---------|-------------|
| Sample Exchange Network | Preloaded `INR`, `USD`, `EUR` exchange rates demonstrating an active arbitrage loop |
| Logarithmic Weight Conversion | Converts each positive finite rate into `-math.log(rate)` |
| Zero-Initialized Distances | Initializes `distance = [0.0] * vertices` to detect negative cycles anywhere in the graph |
| Custom Exchange Rate Entry | Allows adding or updating directed exchange rates interactively (Option `3`) |
| Reset Sample Data | Restores the default `INR`–`USD`–`EUR` rates on demand (Option `4`) |
| Cycle Reconstruction | Traces `predecessor[]` pointers to print the exact currency loop (`INR -> USD -> EUR -> INR`) |

---

# 🧠 Bellman–Ford Algorithm Summary

### Steps:
1. Convert every exchange rate `(source, destination, rate)` into a directed edge `(u, v, -math.log(rate))`.
2. Initialize `distance = [0.0] * vertices` and `predecessor = [None] * vertices`.
3. Repeat `V - 1` times:
   - Relax each edge `(u, v, weight)`: if `distance[u] + weight < distance[v] - 1e-12`, update `distance[v]` and `predecessor[v] = u`.
   - Stop early if a pass produces no updates.
4. Run one additional check across all edges: if any edge can still be relaxed, trace `predecessor[]` to reconstruct and display the negative-weight arbitrage cycle.

### Time & Space Complexity:
- **Time Complexity:** **O(V × E)**
- **Space Complexity:** **O(V + E)**

---

# 🎯 Sample Currency Network (Built-in Data in `bellman_ford.py`)

### Currencies (`CURRENCIES`):

| Index | Currency |
|-------|----------|
| `0` | `INR` |
| `1` | `USD` |
| `2` | `EUR` |

### Exchange Rates & Transformed Weights (`RATES`):

| From | To | Exchange Rate | Transformed Weight (`-math.log(rate)`) |
|------|----|---------------|----------------------------------------|
| `INR` | `USD` | `0.012` | `4.422849` |
| `USD` | `EUR` | `0.92` | `0.083382` |
| `EUR` | `INR` | `92.0` | `-4.521789` |

Sum of cycle weights: `4.422849 + 0.083382 + (-4.521789) = -0.015558 < 0` (**Arbitrage Cycle**).

---

# 💻 **How to Run**

From inside the `Exp6_BellmanFord_Arbitrage` folder:

```bash
python bellman_ford.py
```

*(Uses Python's built-in `math` module; no external libraries required.)*

---

# 🧪 **Sample Output (Menu Option 2 — Run Bellman–Ford Algorithm)**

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
Experiment   : 6 - Bellman-Ford Currency Arbitrage
======================================================================

MAIN MENU
=================================================================
1. Display Currencies and Exchange Rates
2. Run Bellman-Ford Algorithm
3. Add Exchange Rate
4. Reset Sample Exchange Rates
0. Exit

Enter your choice: 2

STARTING BELLMAN-FORD ALGORITHM
======================================================================

EXCHANGE RATE DATA
INR -> USD | Rate: 0.012
USD -> EUR | Rate: 0.92
EUR -> INR | Rate: 92.0

CONVERTED EDGE WEIGHTS
INR -> USD | -log(rate): 4.422849
USD -> EUR | -log(rate): 0.083382
EUR -> INR | -log(rate): -4.521789

BELLMAN-FORD RELAXATION PROCESS
----------------------------------------------------------------------

PASS 1
No update: INR -> USD
No update: USD -> EUR
Updated: INR | Previous currency: EUR | New distance: -4.521789

PASS 2
Updated: USD | Previous currency: INR | New distance: -0.09894
No update: USD -> EUR
No update: EUR -> INR

======================================================================
ARBITRAGE DETECTION
======================================================================

POTENTIAL ARBITRAGE CYCLE DETECTED!
Further improvement possible through: USD -> EUR

Detected currency cycle:
INR -> USD -> EUR -> INR

ALGORITHM SUMMARY
----------------------------------------------------------------------
Total currencies: 3
Total exchange connections: 3
```

---

# 📘 Conclusion

In this experiment, we:
- Modeled a **currency exchange network** (`INR`, `USD`, `EUR`) as a directed weighted graph in Python
- Converted multiplicative exchange rates into additive weights using `-math.log(rate)`
- Implemented **Bellman–Ford relaxation** and negative-cycle backtracking
- Verified arbitrage detection on the cycle `INR -> USD -> EUR -> INR` (`0.012 × 0.92 × 92.0 = 1.01568`)

---

# Author

**Aditya Kiran Kumbhar** (PRN: `26261002`)  
*Student, F.Y. M.Tech (Computer Science and Engineering)*  
**Government College of Engineering, Karad (GCEK)**  

**Subject:** CS2110 – Advanced Data Structures and Algorithms (ADSA)  
**Academic Year:** 2026-2027  
**Experiment:** ADSA Laboratory — Experiment 6 (Bellman–Ford Currency Arbitrage)
