# **Experiment 2 — Sorting Algorithms Visualization & Step-by-Step Analysis**

**Course:** CS2110 – Advanced Data Structures and Algorithms  
**Lab:** ADSA Laboratory  
**Experiment Title:** Implementation & Step-by-Step Visualization of Bubble Sort and Quick Sort  
**Language Used:** Python  
**Application Example:** Interactive CLI Sorting Visualizer with Pass/Partition Execution Logs  

## 👨‍💻 **Author & Academic Information**

**Author:** **Aditya Kiran Kumbhar**  
**PRN:** 26261002  
**Program:** First Year (Sem - I) M.Tech (Computer Science and Engineering)  
**Institution:** Government College of Engineering, Karad (GCEK)  
**University:** Shivaji University, Kolhapur  
**Academic Year:** 2026-2027

---

## 🎯 **Aim & Objectives**

### **Primary Aim:**
To implement **Bubble Sort** and **Quick Sort** in Python with visible step-by-step execution logs that demonstrate comparisons, swaps, passes, and pivot partitioning.

### **Specific Objectives:**
1. **Implement** Bubble Sort (with early-exit optimization) and Lomuto-partition Quick Sort
2. **Visualize** every comparison, swap, pass, and pivot placement in the console
3. **Compare** iterative exchange sorting against divide-and-conquer partitioning on identical arrays
4. **Create** a resilient interactive CLI menu with default fallback input (`[34, 12, 7, 89, 45, 23]`)
5. **Verify** correctness automatically when running both algorithms side by side

---

## 🧠 **Algorithmic Overview & Theoretical Foundation**

### **1️⃣ BUBBLE SORT — Exchange-Based Sorting with Early Termination**
```python
def bubble_sort(values):
    data = values[:]
    for i in range(len(data) - 1):
        swapped = False
        for j in range(len(data) - 1 - i):
            if data[j] > data[j + 1]:
                data[j], data[j + 1] = data[j + 1], data[j]
                swapped = True
        if not swapped:
            break
    return data
```
**Key Characteristics:**
- **Paradigm:** Iterative Comparison & Adjacent Exchange
- **Stability:** ✅ Stable (only swaps when `data[j] > data[j + 1]`)
- **Type:** Comparison-based, In-place (`O(1)` auxiliary space; operates on a shallow copy `values[:]`)
- **Adaptive:** ✅ Yes — terminates early if a complete pass makes zero swaps (`O(n)` best case)
- **Best for:** Educational step tracing, small datasets, and nearly-sorted arrays

### **2️⃣ QUICK SORT — Divide & Conquer Partitioning (Lomuto Scheme)**
```python
def partition(data, low, high):
    pivot = data[high]
    i = low - 1
    for j in range(low, high):
        if data[j] <= pivot:
            i += 1
            data[i], data[j] = data[j], data[i]
    data[i + 1], data[high] = data[high], data[i + 1]
    return i + 1

def quick_sort(data, low, high):
    if low < high:
        pivot_index = partition(data, low, high)
        quick_sort(data, low, pivot_index - 1)
        quick_sort(data, pivot_index + 1, high)
    return data
```
**Key Characteristics:**
- **Paradigm:** Divide and Conquer (Partition-Based)
- **Stability:** ❌ Unstable (non-adjacent swaps can alter relative order of equal keys)
- **Type:** Comparison-based, In-place (`O(log n)` average recursion stack)
- **Pivot Strategy:** Last element (`data[high]`) using Lomuto partition scheme
- **Best for:** General-purpose in-memory sorting on large datasets

---

## 🏗️ **System Architecture & Implementation**

### **File Structure**
```text
Exp2_SortingAlgorithms/
├── sorting.py             # Bubble Sort, Quick Sort, step logger & interactive CLI
└── README.md              # This documentation
```

### **Modular Design**

| Function | Responsibility | Key Operations |
|----------|---------------|----------------|
| `bubble_sort(values)` | Adjacent pass sorting | Copies input (`values[:]`), logs passes, comparisons, swaps, and early exit |
| `partition(data, low, high)` | Lomuto partitioning | Selects `data[high]` as pivot, moves elements `<= pivot` left, places pivot |
| `quick_sort(data, low, high)` | Recursive divide-and-conquer | Recursively partitions left `[low, pivot_index - 1]` and right `[pivot_index + 1, high]` |
| `read_numbers()` | Input parsing & fallback | Reads space-separated integers or defaults to `[34, 12, 7, 89, 45, 23]` |
| `main()` | Interactive CLI controller | Menu loop supporting Bubble Sort, Quick Sort, or combined verification |

---

## 🚀 **Features & Innovations**

### **✅ Core Features**
1. **Interactive Menu System** – Choose Bubble Sort (`1`), Quick Sort (`2`), Both (`3`), or Exit (`0`)
2. **Step-by-Step Execution Logs** – Prints every comparison, swap, pass summary, and pivot placement
3. **Default Sample Fallback** – Pressing `ENTER` on empty input automatically loads `[34, 12, 7, 89, 45, 23]`
4. **Non-Destructive Input Handling** – Passes `original[:]` so both algorithms sort the exact same initial list
5. **Cross-Verification Mode** – Option `3` asserts `bubble_result == quick_result` after execution

---

## 📊 **Complexity Analysis & Comparison**

### **Asymptotic Analysis Table**

| Algorithm | Best Time | Average Time | Worst Time | Space Complexity | Stability | Adaptive |
|-----------|-----------|--------------|------------|------------------|-----------|----------|
| **Bubble Sort** | O(n) | O(n²) | O(n²) | O(1) auxiliary | ✅ Yes | ✅ Yes |
| **Quick Sort** | O(n log n) | O(n log n) | O(n²) | O(log n) avg / O(n) worst stack | ❌ No | ❌ No |

### **Detailed Complexity Breakdown**

#### **Bubble Sort**
```text
Best Case: Already sorted → 1 pass of (n - 1) comparisons, 0 swaps → Θ(n)
Average Case: Random order → n(n - 1)/2 comparisons → Θ(n²)
Worst Case: Reverse sorted → n(n - 1)/2 comparisons and swaps → Θ(n²)
Space: Θ(1) extra space (excluding input copy)
```

#### **Quick Sort**
```text
Best Case: Balanced partitions → T(n) = 2T(n/2) + Θ(n) → Θ(n log n)
Average Case: Random input → Θ(n log n)
Worst Case: Already sorted / reverse sorted with last-element pivot → Θ(n²)
Space: Θ(log n) call stack (average), Θ(n) call stack (worst)
```

---

## 📋 **Input/Output Specifications**

### **Input Format**
```text
Enter choice: 3
Enter integers separated by spaces (ENTER NUMBERS): 
```
*(Pressing `ENTER` directly uses the built-in sample array `[34, 12, 7, 89, 45, 23]`, or you can type custom integers such as `64 34 25 12 22 11`.)*

### **Sample Visualization Output (Default Sample `[34, 12, 7, 89, 45, 23]`)**
```text
========================================================================
EXPERIMENT 2: SORTING ALGORITHMS
Government College of Engineering, Karad
First Year (Sem - I) M. Tech. Computer Science and Engineering
CS2110: Advanced Data Structures and Algorithms
Student: Aditya Kiran Kumbhar | PRN: 26261002
========================================================================

Original array: [34, 12, 7, 89, 45, 23]

BUBBLE SORT: Initial array: [34, 12, 7, 89, 45, 23]

PASS 1
Compare 34 and 12
Swap: [12, 34, 7, 89, 45, 23]
Compare 34 and 7
Swap: [12, 7, 34, 89, 45, 23]
Compare 34 and 89
Compare 89 and 45
Swap: [12, 7, 34, 45, 89, 23]
Compare 89 and 23
Swap: [12, 7, 34, 45, 23, 89]
Array after pass: [12, 7, 34, 45, 23, 89]
...
FINAL BUBBLE SORT RESULT: [7, 12, 23, 34, 45, 89]

Partition range: 0 to 5 | Pivot: 23
Compare 34 with pivot 23
Compare 12 with pivot 23
Move smaller/equal value left: [12, 34, 7, 89, 45, 23]
Compare 7 with pivot 23
Move smaller/equal value left: [12, 7, 34, 89, 45, 23]
Compare 89 with pivot 23
Compare 45 with pivot 23
Pivot placed at index 2 : [12, 7, 23, 89, 45, 34]
...
FINAL QUICK SORT RESULT: [7, 12, 23, 34, 45, 89]
Verification successful: both algorithms agree.
```

---

## 🔧 **Execution Instructions**

### **Requirements**
- **Python Version:** Python 3.8+
- **Dependencies:** Standard library only (no external packages required)

### **Run Command**
```bash
python sorting.py
```

---

## 📈 **Educational Value & Learning Outcomes**

1. **Algorithmic Transparency** – Observing every comparison and swap clarifies why Bubble Sort performs `O(n²)` operations while Quick Sort partitions subarrays logarithmically.
2. **Early-Exit Optimization** – Tracking the `swapped` boolean flag demonstrates how adaptive checks avoid redundant passes on sorted inputs.
3. **Pivot Mechanics** – Step-by-step Lomuto partitioning shows how elements `<= pivot` accumulate on the left boundary before final pivot placement.
4. **Defensive CLI Programming** – Graceful exception handling (`ValueError`, `KeyboardInterrupt`, `EOFError`) ensures clean execution in terminal environments.

---

## 🏆 **Conclusion**

This experiment bridges theoretical complexity analysis with live execution tracing in Python:
- **Bubble Sort** is simple, stable, and adaptive (`O(n)` on sorted data) but scales quadratically (`O(n²)`) on unsorted arrays.
- **Quick Sort** achieves `O(n log n)` average performance through recursive partitioning, making it significantly faster on larger datasets.
- Running both side-by-side on `[34, 12, 7, 89, 45, 23]` validates identical sorted output `[7, 12, 23, 34, 45, 89]` while contrasting their internal mechanics.

---

## 👨‍💻 **Author & Academic Information**

**Author:** **Aditya Kiran Kumbhar**  
**PRN:** 26261002  
**Program:** First Year (Sem - I) M.Tech (Computer Science and Engineering)  
**Institution:** Government College of Engineering, Karad (GCEK)  
**University:** Shivaji University, Kolhapur  
**Academic Year:** 2026-2027  
**Course:** CS2110 – Advanced Data Structures and Algorithms  
**Experiment:** ADSA Laboratory — Experiment 2
