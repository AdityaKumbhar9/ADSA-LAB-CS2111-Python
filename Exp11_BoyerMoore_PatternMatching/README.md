# Experiment 11 — Boyer–Moore Pattern Matching Algorithm

**Course:** CS2110 – Advanced Data Structures & Algorithms  
**Lab:** ADSA Laboratory  
**Experiment Title:** Pattern Matching Using Boyer–Moore Algorithm (Bad-Character Heuristic)  
**Language Used:** Python  
**Application Example:** Exact Substring & Overlapping Pattern Matching (`TEXT = "ABACAABACCABACABAABB"`, `PATTERN = "ABAC"`)

## 👨‍💻 **Author & Academic Information**

**Author:** **Aditya Kiran Kumbhar**  
**PRN:** 26261002  
**Program:** First Year (Sem - I) M.Tech (Computer Science and Engineering)  
**Institution:** Government College of Engineering, Karad (GCEK)  
**University:** Shivaji University, Kolhapur  
**Academic Year:** 2026-2027

---

## **Aim**

To implement the **Boyer–Moore Pattern Matching Algorithm** in Python using the **Bad-Character Heuristic** and demonstrate right-to-left character comparison, bad-character shift calculation, and overlapping match detection.

---

## **Overview of Boyer–Moore Algorithm**

The **Boyer–Moore Algorithm** is a high-speed string-searching algorithm widely used in text editors, log analyzers, compilers, and search tools. Rather than scanning left-to-right and shifting by 1 on every mismatch, it compares pattern characters **from right to left** and skips ahead using a preprocessed lookup table.

### ✔ Bad-Character Heuristic
- Build a dictionary (`self.last`) mapping each character in `pattern` to its **rightmost index** in `pattern`.
- Align `pattern` at index `shift` in `text` and compare from `j = m - 1` down to `0`.
- When a mismatch occurs at `text[shift + j]`, look up `last_position = self.last.get(bad_char, -1)` and shift forward by:
  ```text
  move = max(1, j - last_position)
  ```
- When a complete match occurs (`j < 0`), record `shift` and advance based on the character immediately following the matched window (`next_char = text[shift + m]`), enabling detection of overlapping patterns.

---

## 🧱 **Data Structures Used (`BoyerMoore` Class)**

- `self.text` (`str`) — Input text string (default: `"ABACAABACCABACABAABB"`, length `20`)
- `self.pattern` (`str`) — Target pattern string (default: `"ABAC"`, length `4`)
- `self.last` (`dict`) — Bad-character last-occurrence lookup table (`{'A': 2, 'B': 1, 'C': 3}`)
- `self.matches` (`list[int]`) — Starting indices where `pattern` occurs in `text`
- `self.shifts` & `self.comparisons` (`int`) — Performance counters tracking total alignments and character comparisons

---

## 📂 **Project Structure**

```text
Exp11_BoyerMoore_PatternMatching/
├── boyer_moore.py
└── README.md
```

---

## **Default Dataset (`TEXT` & `PATTERN` in `boyer_moore.py`)**

- **Text (`TEXT`):** `"ABACAABACCABACABAABB"` (Length: `20`)
- **Pattern (`PATTERN`):** `"ABAC"` (Length: `4`)

### Bad-Character Last Occurrence Table (`self.last`)

| Character | Last Index in `"ABAC"` |
|-----------|------------------------|
| `'A'` | `2` |
| `'B'` | `1` |
| `'C'` | `3` |

---

## **How to Run**

From inside the `Exp11_BoyerMoore_PatternMatching` folder:

```bash
python boyer_moore.py
```

*(Uses Python standard library only; no external dependencies required.)*

---

## 📜 **Sample Output (Menu Option 4 & Option 6)**

### **Detailed Search Results (Option 4):**
```text
============================================================
BOYER-MOORE PATTERN MATCHING
BAD-CHARACTER HEURISTIC
============================================================
Text    : 'ABACAABACCABACABAABB'
Pattern : 'ABAC'

BAD-CHARACTER LAST OCCURRENCE TABLE
----------------------------------------
'A' : 2
'B' : 1
'C' : 3

SEARCH PROCESS
------------------------------------------------------------

Shift position: 0
Text    : ABACAABACCABACABAABB
Pattern : ABAC
Compare Pattern[3] = 'C' with Text[3] = 'C' -> MATCH
Compare Pattern[2] = 'A' with Text[2] = 'A' -> MATCH
Compare Pattern[1] = 'B' with Text[1] = 'B' -> MATCH
Compare Pattern[0] = 'A' with Text[0] = 'A' -> MATCH

Pattern found at index: 0
Next alignment shift: 2
...
============================================================
FINAL SEARCH RESULTS
============================================================
Text    : 'ABACAABACCABACABAABB'
Pattern : 'ABAC'

Pattern found at indices: [0, 5, 10, 14]
Total occurrences: 4

Matched substrings:
Index 0 : 'ABAC'
Index 5 : 'ABAC'
Index 10 : 'ABAC'
Index 14 : 'ABAC'

ALGORITHM STATISTICS
----------------------------------------
Total alignments : 7
Character comparisons: 19

TIME COMPLEXITY
Best Case  : O(n/m) approximately for favorable patterns
Worst Case : O(n * m) for this basic heuristic
Space      : O(k) for the bad-character table
============================================================
```

### **Visual Match Positions (Option 6):**
```text
VISUAL MATCH POSITIONS
-------------------------------------------------------
Text : ABACAABACCABACABAABB
       ^^^^ ^^^^^^^^^ ^^^^^^
Pattern: ABAC
Indices: [0, 5, 10, 14]
```

*(Note: Indices `10` and `14` show back-to-back matches in `"ABACABAC"`, detected across only `7` alignments instead of `17` brute-force shifts.)*

---

## **Algorithm Summary**

### 🔹 *Bad-Character Preprocessing (`build_bad_character_table`)*
1. Initialize empty dictionary `self.last = {}`.
2. Iterate `for i, char in enumerate(self.pattern)` and record `self.last[char] = i`.

### 🔹 *Pattern Matching Phase (`search`)*
1. Start at `shift = 0` while `shift <= n - m`.
2. Compare from rightmost index `j = m - 1` down to `0`.
3. On mismatch at `text[shift + j]`, shift by `max(1, j - self.last.get(bad_char, -1))`.
4. On full match (`j < 0`), record `shift` and compute next alignment shift using `text[shift + m]`.

### 🔹 *Complexity Analysis*

| Case | Complexity |
|------|------------|
| Best Case | **O(n / m)** |
| Worst Case | **O(n × m)** |
| Space Complexity | **O(k)** (unique characters in pattern) |

---

## **Conclusion**

This experiment demonstrates:
- Object-oriented implementation of **Boyer–Moore Pattern Matching** in Python using the **Bad-Character Heuristic**
- Right-to-left character comparisons that skip multiple indices on mismatches
- Finding all **4 occurrences** of `"ABAC"` in `"ABACAABACCABACABAABB"` at indices `[0, 5, 10, 14]` in just **7 alignments** and **19 character comparisons**

---

## **Author**

**Aditya Kiran Kumbhar** (PRN: `26261002`)  
*Student, F.Y. M.Tech (Computer Science & Engineering)*  
**Government College of Engineering, Karad (GCEK)**  

**Subject:** CS2110 – Advanced Data Structures and Algorithms (ADSA)  
**Academic Year:** 2026-2027  
**Experiment:** ADSA Laboratory — Experiment 11 (Boyer–Moore Pattern Matching)
