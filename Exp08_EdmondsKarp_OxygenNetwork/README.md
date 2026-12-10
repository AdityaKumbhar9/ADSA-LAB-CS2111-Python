# **Experiment 8 — Dynamic Edmonds–Karp Implementation (Hospital Oxygen Supply Network)**

**Course:** CS2110 – Advanced Data Structures & Algorithms  
**Lab:** ADSA Laboratory  
**Experiment Title:** Dynamic Edmonds–Karp Maximum Flow & Minimum Cut System  
**Language Used:** Python  
**Real-Time Scenario:** Karad Hospital Oxygen Supply Network Optimization

## 👨‍💻 **Author & Academic Information**

**Author:** **Aditya Kiran Kumbhar**  
**PRN:** 26261002  
**Program:** First Year (Sem - I) M.Tech (Computer Science and Engineering)  
**Institution:** Government College of Engineering, Karad (GCEK)  
**University:** Shivaji University, Kolhapur  
**Academic Year:** 2026-2027

---

# **Real-Time Scenario — Hospital Oxygen Supply Network**

During medical emergencies, oxygen must be distributed reliably from a central supply depot through intermediate storage and distribution hubs to hospital care units:

- **Karad Supply Depot** (`Source`)
- **Storage A** and **Storage B**
- **Distribution Hub**
- **Hospital A** and **Hospital B** (`Destination / Sink`)

Each pipeline connection has a maximum flow capacity. Using an object-oriented `FlowNetwork` model, engineers can both compute the **maximum deliverable oxygen flow** and **dynamically modify** locations, connections, capacities, or source/destination endpoints in real time.

---

# **Aim**

To implement an interactive, object-oriented **Dynamic Edmonds–Karp Maximum Flow** system in Python that supports live graph editing (adding/renaming/removing vertices and edges, updating capacities, changing source/sink) alongside BFS-based augmenting path discovery and Max-Flow Min-Cut verification.

---

# **Graph Model (`FlowNetwork` in `oxygen_network.py`)**

### **Default Locations (`DEFAULT_NAMES`)**

| Index | Location Name | Role |
|-------|---------------|------|
| `0` | `Karad Supply Depot` | `SOURCE` |
| `1` | `Storage A` | Intermediate Node |
| `2` | `Storage B` | Intermediate Node |
| `3` | `Distribution Hub` | Intermediate Node |
| `4` | `Hospital A` | Intermediate Node |
| `5` | `Hospital B` | `DESTINATION` |

### **Default Oxygen Pipelines (`DEFAULT_EDGES`)**

| Pipeline Connection | Capacity |
|---------------------|----------|
| `Karad Supply Depot -> Storage A` | `10` |
| `Karad Supply Depot -> Storage B` | `10` |
| `Storage A -> Storage B` | `2` |
| `Storage A -> Distribution Hub` | `4` |
| `Storage A -> Hospital A` | `8` |
| `Storage B -> Hospital A` | `9` |
| `Distribution Hub -> Hospital B` | `10` |
| `Hospital A -> Distribution Hub` | `6` |
| `Hospital A -> Hospital B` | `10` |

---

# **Project Structure**

```text
Exp8_EdmondsKarp_OxygenNetwork/
├── oxygen_network.py
└── README.md
```

---

# 🧠 **Features & Architecture**

### **Core `FlowNetwork` Capabilities:**
1. **Dynamic Vertex Operations:** Add (`add_vertex`), rename (`rename_vertex`), or remove (`remove_vertex`) locations with automatic index remapping for edges, source, and sink.
2. **Dynamic Edge Operations:** Add (`add_edge`), edit capacity (`edit_edge`), or remove (`remove_edge`) directed connections with strict validation.
3. **Configurable Endpoints:** Switch `source` and `sink` dynamically (`set_source_sink`).
4. **Step-by-Step Edmonds–Karp Execution (`run_edmonds_karp`):** Displays BFS node discoveries, augmenting routes by location name, bottleneck capacities, forward/reverse residual updates, and updated residual matrices.
5. **Max-Flow Min-Cut Verification:** Partitions nodes into source-side and destination-side cuts and verifies `Maximum Flow == Minimum Cut Capacity`.

### **Complexity:**
- **Time Complexity:** **O(V × E²)**
- **Space Complexity:** **O(V²)**

---

# 💻 **How to Run**

From inside the `Exp8_EdmondsKarp_OxygenNetwork` folder:

```bash
python oxygen_network.py
```

*(Uses Python's built-in `collections.deque`, `copy.deepcopy`, `sys`, and `traceback` modules.)*

---

# 🧪 **Sample Output (Default Oxygen Supply Network — Option 2)**

```text
========================================================================
       GOVERNMENT COLLEGE OF ENGINEERING, KARAD
========================================================================
Student Name : Aditya Kiran Kumbhar
PRN          : 26261002
Department   : Computer Science and Engineering
Programme    : M. Tech.
Year         : First Year
Semester     : I
Subject      : Advanced Data Structures and Algorithms
Subject Code : CS2110
Experiment   : 8 - Dynamic Edmonds-Karp Maximum Flow
========================================================================

AUGMENTING PATH: 1
Selected route:
Karad Supply Depot -> Storage A -> Distribution Hub -> Hospital B
Bottleneck capacity: 4
Total distributed flow: 4

AUGMENTING PATH: 2
Selected route:
Karad Supply Depot -> Storage A -> Hospital A -> Hospital B
Bottleneck capacity: 6
Total distributed flow: 10

AUGMENTING PATH: 3
Selected route:
Karad Supply Depot -> Storage B -> Hospital A -> Hospital B
Bottleneck capacity: 4
Total distributed flow: 14

AUGMENTING PATH: 4
Selected route:
Karad Supply Depot -> Storage B -> Hospital A -> Distribution Hub -> Hospital B
Bottleneck capacity: 5
Total distributed flow: 19

========================================================================
FINAL OXYGEN SUPPLY NETWORK RESULTS
========================================================================

MAXIMUM OXYGEN FLOW: 19

SOURCE SIDE OF MINIMUM CUT
- Karad Supply Depot
- Storage A
- Storage B
- Distribution Hub
- Hospital A

DESTINATION SIDE OF MINIMUM CUT
- Hospital B

MINIMUM CUT CONNECTIONS
------------------------------------------------------------------------
Distribution Hub -> Hospital B | Capacity: 10
Hospital A -> Hospital B | Capacity: 10

MINIMUM CUT CAPACITY: 19

MAX-FLOW MIN-CUT THEOREM VERIFICATION
------------------------------------------------------------------------
Maximum Flow = 19
Minimum Cut = 19

Maximum Flow = Minimum Cut
Max-Flow Min-Cut Theorem verified successfully.

Total augmenting paths: 4
```

*(Note: When `Karad Supply Depot -> Storage A` (cap `10`) and `Karad Supply Depot -> Storage B` (cap `10`) feed into `Hospital B` via `Distribution Hub -> Hospital B` (cap `10`) and `Hospital A -> Hospital B` (cap `10`), the network reaches maximum oxygen flow of **19 units** across 4 augmenting paths.)*

---

# **Conclusion**

In this experiment, we:
- Built a dynamic **Hospital Oxygen Supply Network** (`FlowNetwork`) in Python
- Supported full runtime graph editing (locations, pipelines, capacities, and endpoints) alongside reset capability
- Executed **Edmonds–Karp BFS maximum flow** across 4 shortest augmenting paths to deliver **19 units** of maximum oxygen flow
- Verified the **Max-Flow Min-Cut Theorem** with matching maximum flow and minimum cut capacity

---

# **Author**

**Aditya Kiran Kumbhar** (PRN: `26261002`)  
*Student, F.Y. M.Tech (Computer Science and Engineering)*  
**Government College of Engineering, Karad (GCEK)**  

**Subject:** CS2110 – Advanced Data Structures and Algorithms (ADSA)  
**Academic Year:** 2026-2027  
**Experiment:** ADSA Laboratory — Experiment 8 (Dynamic Edmonds–Karp Maximum Flow)
