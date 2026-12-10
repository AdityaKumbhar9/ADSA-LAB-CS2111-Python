# Experiment 1 — Skip List Implementation (Student Database)

**Course:** CS2110 – Advanced Data Structures and Algorithms  
**Lab:** ADSA Laboratory  
**Experiment Title:** Operations on Skip Lists  
**Language Used:** Python  
**Application Example:** Student Database Management (Insert, Search, Delete, Display)

## 👨‍💻 **Author & Academic Information**

**Author:** **Aditya Kiran Kumbhar**  
**PRN:** 26261002  
**Program:** First Year (Sem - I) M.Tech (Computer Science and Engineering)  
**Institution:** Government College of Engineering, Karad (GCEK)  
**University:** Shivaji University, Kolhapur  
**Academic Year:** 2026-2027

---

## **Aim**

To implement the **Skip List** data structure in Python and perform the following operations:  
- Insertion / updating of student records  
- Searching a student by roll number  
- Deleting a student record  
- Displaying all students in sorted order  

A skip list provides **O(log n)** average performance for insert, search, and delete, similar to balanced trees while remaining straightforward to implement.

---

## **Overview of Skip List**

A **Skip List** is a probabilistic data structure built using multiple levels of linked lists.  
Each element may appear in more than one level depending on randomized level promotion (`p = 0.5`).

### Why Skip Lists?
- Faster search (**O(log n)**) compared to standard singly linked lists (**O(n)**)  
- Simpler implementation compared to AVL or Red-Black trees  
- Uses probability-based level generation (`random.random() < p`)  

---

## 🧱 **Data Structures Used**

### **StudentNode Class**
Each node stores:
- `roll` (`int`) — Student roll number (key)
- `name` (`str`) — Full name of the student
- `marks` (`float`) — Student marks
- `forward` (`list`) — List of forward references across levels `0` to `level`

### **SkipListStudentDB Class**
Stores:
- `max_level` (`int`, default `4`) — Maximum permitted skip list level
- `p` (`float`, default `0.5`) — Probability threshold for promoting a node
- `header` (`StudentNode`) — Sentinel header node (`roll = -1`)
- `level` (`int`) — Current highest active level in the skip list

---

## 📂 **Project Structure**

```text
Exp1_SkipList_StudentDB/
├── skiplist_db.py
└── README.md
```

---

## **Features Implemented**

| Operation | Description |
|----------|-------------|
| Insert / Update Student | Adds a new student record or updates existing name/marks if roll exists |
| Search Student | Finds a student record by roll number across Express lanes |
| Delete Student | Removes a student record and adjusts active list levels |
| Display All | Traverses level `0` to show all records in sorted roll order |
| Preloaded Demo Data | Automatically loads 10 student records on startup |

---

## 👨‍🎓 **Preloaded Demo Students**

The program automatically loads 10 student records on startup:

| Roll No | Name | Marks |
|--------|-------------------|-------|
| 201 | Aditya Kiran Kumbhar | 94.80 |
| 202 | Ranveer Jadhav | 91.50 |
| 203 | Ananya Deshpande | 88.40 |
| 204 | Siddharth Kulkarni | 84.75 |
| 205 | Tanvi Chavan | 96.20 |
| 206 | Omkar Shinde | 79.60 |
| 207 | Pranav Gaikwad | 86.10 |
| 208 | Meera Patwardhan | 92.30 |
| 209 | Rohan Bhosale | 81.90 |
| 210 | Shruti Sawant | 89.45 |

---

## **How to Run**

From inside the `Exp1_SkipList_StudentDB` folder:

```bash
python skiplist_db.py
```

*(Note: No external third-party libraries are required; uses Python's built-in `random` module.)*

---

## 📜 **Sample Output**

```text
10 demo student records loaded successfully!

===== Student Database using Skip List =====
1. Insert / Update Student
2. Search Student by Roll
3. Delete Student by Roll
4. Display All Students
5. Exit
Enter your choice: 4

Roll     Name                   Marks   
----------------------------------------
201      Aditya Kiran Kumbhar   94.80   
202      Ranveer Jadhav         91.50   
203      Ananya Deshpande       88.40   
204      Siddharth Kulkarni     84.75   
205      Tanvi Chavan           96.20   
206      Omkar Shinde           79.60   
207      Pranav Gaikwad         86.10   
208      Meera Patwardhan       92.30   
209      Rohan Bhosale          81.90   
210      Shruti Sawant          89.45   
----------------------------------------
```

---

## **Algorithm Summary**

### 🔹 *Insertion Algorithm*
1. Start from the highest active level (`self.level`) down to `0`
2. Move forward while `curr.forward[i].roll < roll`
3. Record predecessor references in `update[i]`
4. If the roll number already exists, update `name` and `marks` in place
5. Otherwise, generate `lvl = random_level()`, create `StudentNode`, and splice forward pointers

### 🔹 *Search Algorithm*
1. Start at `header` from the highest active level
2. Drop down levels whenever the next node's roll number is greater than or equal to target
3. Verify exact match at level `0`

### 🔹 *Deletion Algorithm*
1. Perform search traversal to populate `update[]`
2. Re-link `update[i].forward[i] = curr.forward[i]` at all levels containing the target node
3. Decrement `self.level` while top levels become empty

---

## **Conclusion**

This experiment demonstrates:
- Efficient object-oriented implementation of a **Skip List** in Python
- Probabilistic balancing without complex tree rotations
- Real-world application in a **Student Database Management System**
- Achieving **O(log n)** average-case search, insertion, and deletion performance

---

## **Author**

**Aditya Kiran Kumbhar** (PRN: `26261002`)  
*Student, F.Y. M.Tech (Computer Science and Engineering)*  
**Government College of Engineering, Karad (GCEK)**  

**Subject:** CS2110 – Advanced Data Structures and Algorithms (ADSA)  
**Academic Year:** 2026-2027  
**Experiment:** ADSA Laboratory — Experiment 1
