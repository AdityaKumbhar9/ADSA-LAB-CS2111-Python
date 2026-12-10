# Experiment 10 — Brute Force Pattern Matching (Naive String Matching)

**Course:** CS2110 – Advanced Data Structures & Algorithms  
**Lab:** ADSA Laboratory  
**Experiment Title:** Implementation of Brute Force Pattern Matching with Character Comparison & Visual Alignment Trace  
**Language Used:** Python  
**Real-Time Application:** Exact Substring Search & Pattern Alignment (`TEXT = "AABAACAADAABAABA"`, `PATTERN = "AABA"`)

## 👨‍💻 **Author & Academic Information**

**Author:** **Aditya Kiran Kumbhar**  
**PRN:** 26261002  
**Program:** First Year (Sem - I) M.Tech (Computer Science and Engineering)  
**Institution:** Government College of Engineering, Karad (GCEK)  
**University:** Shivaji University, Kolhapur  
**Academic Year:** 2026-2027

---

# **Real-Time Scenario — Exact Substring & Pattern Search**

Searching for every occurrence of a target pattern inside a larger text string—including **overlapping occurrences**—is a core operation in text editors, log analyzers, DNA sequence scanners, and document search tools.

The **Brute-Force (Naive) Pattern Matching** algorithm slides the pattern one index at a time across the text and verifies character-by-character alignment at every shift.

---

# **Aim**

To implement the **Brute-Force Pattern Matching** algorithm in Python (`BruteForcePatternMatching`) with visual character alignment, comparison counting, shift tracking, and match index highlighting.

---

# 🧠 **Algorithm Explanation**

Given:
- `text` of length `n` (`"AABAACAADAABAABA"`, `n = 16`)
- `pattern` of length `m` (`"AABA"`, `m = 4`)

### ✔ Steps:
1. Iterate over every valid starting shift `i` from `0` to `n - m` (`0` to `12`, totaling `13` shifts).
2. At shift `i`, compare `text[i + j]` with `pattern[j]` for `j = 0, 1, ..., m - 1`.
3. Increment `comparisons` on each character check; break immediately on mismatch.
4. If `j == m`, all characters matched—record index `i` in `matches`.
5. Display all match indices (`[0, 9, 12]`), total shifts, and total character comparisons.

### ✔ Time & Space Complexity:
- **Best Case:** **O(n)** (when the first character mismatches at every shift)
- **Worst Case:** **O(n × m)** (when repeated prefixes match up to the last character at every shift)
- **Space Complexity:** **O(k)** for storing `k` matching indices

---

# **Project Structure**

```text
Exp10_BruteForcePatternMatching/
├── brute_force.py
└── README.md
```

---

# **Default Dataset (`TEXT` & `PATTERN` in `brute_force.py`)**

- **Default Text (`TEXT`):** `"AABAACAADAABAABA"` (Length: `16`)
- **Default Pattern (`PATTERN`):** `"AABA"` (Length: `4`)

---

# 💻 **How to Run**

From inside the `Exp10_BruteForcePatternMatching` folder:

```bash
python brute_force.py
```

*(Uses Python standard library only; no external dependencies required.)*

---

# **Sample Output (Menu Option 4 & Option 6)**

### **Detailed Search Results (Option 4):**
```text
=======================================================
BRUTE FORCE PATTERN MATCHING
=======================================================
Text    : 'AABAACAADAABAABA'
Pattern : 'AABA'

Shift: 0
Text    : AABAACAADAABAABA
Pattern : AABA
          ^^^^
Comparisons:
  Text[0] = 'A'  vs  Pattern[0] = 'A'  -> MATCH
  Text[1] = 'A'  vs  Pattern[1] = 'A'  -> MATCH
  Text[2] = 'B'  vs  Pattern[2] = 'B'  -> MATCH
  Text[3] = 'A'  vs  Pattern[3] = 'A'  -> MATCH
  Pattern found at index: 0
...
=======================================================
SEARCH RESULTS
=======================================================
Text              : 'AABAACAADAABAABA'
Pattern           : 'AABA'
Pattern found at  : [0, 9, 12]
Total occurrences : 3

Matched substrings:
  Index 0 : 'AABA'
  Index 9 : 'AABA'
  Index 12 : 'AABA'

Algorithm statistics:
Total shifts      : 13
Character comparisons: 27

Complexity:
Best Case  : O(n)
Worst Case : O(n * m)
Space      : O(k) for storing k match positions
=======================================================
```

### **Visual Match Positions (Option 6):**
```text
VISUAL MATCH POSITIONS
-------------------------------------------------------
Text : AABAACAADAABAABA
       ^^^^     ^^^^^^^
Pattern: AABA
Match indices: [0, 9, 12]
```

*(Note: Indices `9` and `12` demonstrate overlapping matches of `"AABA"` inside `"AABAABA"`.)*

---

# **Conclusion**

In this experiment, we:
- Implemented the **Brute-Force Pattern Matching** algorithm in Python using the `BruteForcePatternMatching` class
- Visualized shift-by-shift alignment (`^` markers) and per-character comparisons
- Detected all **3 occurrences** (including overlapping matches at indices `0`, `9`, and `12`) in `"AABAACAADAABAABA"` across `13` shifts and `27` character comparisons

---

# Author

**Aditya Kiran Kumbhar** (PRN: `26261002`)  
*Student, F.Y. M.Tech (Computer Science and Engineering)*  
**Government College of Engineering, Karad (GCEK)**  

**Subject:** CS2110 – Advanced Data Structures and Algorithms (ADSA)  
**Academic Year:** 2026-2027  
**Experiment:** ADSA Laboratory — Experiment 10 (Brute-Force Pattern Matching)
