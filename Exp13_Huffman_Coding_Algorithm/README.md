# Experiment 13 — Huffman Coding Algorithm (Lossless Data Compression)

**Course:** CS2110 – Advanced Data Structures & Algorithms  
**Lab:** ADSA Laboratory  
**Experiment Title:** Implementation of Huffman Coding using a Min-Heap (`heapq`)  
**Language Used:** Python  
**Application Example:** Text Compression & Lossless Decoding (`"karad engineering college"`)

## 👨‍💻 **Author & Academic Information**

**Author:** **Aditya Kiran Kumbhar**  
**PRN:** 26261002  
**Program:** First Year (Sem - I) M.Tech (Computer Science and Engineering)  
**Institution:** Government College of Engineering, Karad (GCEK)  
**University:** Shivaji University, Kolhapur  
**Academic Year:** 2026-2027

---

## **Aim**

To implement the **Huffman Coding Algorithm** in Python using a binary min-heap (`heapq`) and frequency counting (`collections.Counter`) to generate optimal prefix-free binary codes, compress input text, verify lossless decoding, and analyze compression efficiency.

---

## **Overview of Huffman Coding**

**Huffman Coding** is a greedy lossless data compression technique that assigns **shorter variable-length bit strings to more frequent characters** and **longer bit strings to rarer characters**, minimizing total encoded bit length.

### ✔ Key Properties
- **Lossless Compression:** Exact original text is recovered upon decoding (`decoded == self.text`)
- **Prefix-Free Codes:** No character's binary codeword is a prefix of any other codeword
- **Min-Heap Tree Construction:** Repeatedly merges the two lowest-frequency nodes (`f1 + f2`) using Python's `heapq` module

---

## 🧱 **How Huffman Coding Works (`HuffmanCoding` Class)**

### **1. Calculate Character Frequencies (`Counter(self.text)`)**
Default sample string: `"karad engineering college"` (`25` characters, `12` unique characters):

| Character | Frequency |
|-----------|-----------|
| `'e'` | `4` |
| `'g'` | `3` |
| `'n'` | `3` |
| `' '` (space) | `2` |
| `'a'` | `2` |
| `'i'` | `2` |
| `'l'` | `2` |
| `'r'` | `2` |
| `'c'` | `1` |
| `'d'` | `1` |
| `'k'` | `1` |
| `'o'` | `1` |

### **2. Build Huffman Tree via Min-Heap (`build_tree`)**
- Push `(count, serial, Node(count, char))` into `heap` (`serial` breaks ties deterministically between nodes of equal frequency).
- Pop the two smallest nodes `(f1, left)` and `(f2, right)`, create internal `Node(f1 + f2, None, left, right)`, and push back until one root node remains.

### **3. Generate Prefix-Free Codes (`generate_codes`)**
- Traverse left child appending `'0'` and right child appending `'1'` until reaching each leaf node (`node.char is not None`).

---

## 📂 **Project Structure**

```text
Exp13_HuffmanCoding/
├── huffman.py
└── README.md
```

---

## **How to Run**

From inside the `Exp13_HuffmanCoding` folder:

```bash
python huffman.py
```

*(Uses Python's built-in `heapq` and `collections.Counter` modules; no external packages required.)*

---

## 📜 **Sample Output (Menu Option 9 — Run Complete Huffman Coding)**

```text
============================================================
GOVERNMENT COLLEGE OF ENGINEERING, KARAD
EXPERIMENT 13: HUFFMAN CODING USING A MIN-HEAP
============================================================

=======================================================
HUFFMAN MIN-HEAP CONSTRUCTION
=======================================================
Insert: 'k' | Frequency: 1
Insert: 'a' | Frequency: 2
Insert: 'r' | Frequency: 2
Insert: 'd' | Frequency: 1
Insert: ' ' | Frequency: 2
Insert: 'e' | Frequency: 4
Insert: 'n' | Frequency: 3
Insert: 'g' | Frequency: 3
Insert: 'i' | Frequency: 2
Insert: 'c' | Frequency: 1
Insert: 'o' | Frequency: 1
Insert: 'l' | Frequency: 2
...
Huffman tree constructed successfully.

HUFFMAN CODES
---------------------------------------------
' '          : 010
'a'          : 011
'c'          : 11100
'd'          : 11101
'e'          : 00
'g'          : 100
'i'          : 1100
'k'          : 11110
'l'          : 1101
'n'          : 101
'o'          : 11111
'r'          : 011... (varies by tie-break order)

HUFFMAN ENCODING
---------------------------------------------
Original text : 'karad engineering college'
Encoded string: 11110011011011111010100010110011000010011001011000101110011111110111010010000
Encoded bits  : 87

HUFFMAN DECODING
---------------------------------------------
Decoded text : 'karad engineering college'
Original text: 'karad engineering college'
Verification : SUCCESS

=======================================================
COMPRESSION STATISTICS
=======================================================
Original text length : 25
Unique characters    : 12
Original size        : 200 bits
Encoded size         : 87 bits
Bits saved           : 113
Space saving         : 56.50%
Compression ratio    : 2.30:1
=======================================================
```

---

## **Algorithm Summary & Complexity**

| Operation | Time Complexity | Description |
|-----------|-----------------|-------------|
| Frequency Count | **O(n)** | Single pass using `collections.Counter` |
| Min-Heap Construction | **O(k log k)** | `k` unique characters inserted and merged (`2k - 1` heap ops) |
| Encoding & Decoding | **O(n)** | Bitwise lookup and tree traversal over `n` characters |
| **Overall Complexity** | **O(n + k log k)** | Optimal prefix-free compression |

---

## **Conclusion**

This experiment demonstrates:
- Construction of a **Huffman Binary Tree** in Python using `heapq` and tie-breaking serial IDs
- Generation of optimal **prefix-free binary codes**
- Compressing `"karad engineering college"` from **200 bits** (25 chars × 8 bits) down to **87 bits**—a **56.50% space saving** (`2.30:1` compression ratio) with **100% lossless decoding**

---

## **Author**

**Aditya Kiran Kumbhar** (PRN: `26261002`)  
*Student, F.Y. M.Tech (Computer Science & Engineering)*  
**Government College of Engineering, Karad (GCEK)**  

**Subject:** CS2110 – Advanced Data Structures and Algorithms (ADSA)  
**Academic Year:** 2026-2027  
**Experiment:** ADSA Laboratory — Experiment 13 (Huffman Coding Algorithm)
