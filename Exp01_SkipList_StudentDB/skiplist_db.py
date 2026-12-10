# ============================================================
# GOVERNMENT COLLEGE OF ENGINEERING, KARAD
# First Year (Sem - I) M. Tech. Computer Science and Engineering
# CS2110: Advanced Data Structures and Algorithms
# Student: Aditya Kiran Kumbhar
# PRN: 26261002
# ============================================================

# EXPERIMENT 2: SORTING ALGORITHMS
# Bubble Sort and Quick Sort with visible step-by-step execution.

STUDENT_NAME = "Aditya Kiran Kumbhar"
PRN = "26261002"

import random

class StudentNode:
    def __init__(self, roll: int, name: str, marks: float, level: int):
        self.roll = roll
        self.name = name
        self.marks = marks
        self.forward = [None] * (level + 1)

class SkipListStudentDB:
    def __init__(self, max_level: int = 4, p: float = 0.5):
        self.max_level = max_level
        self.p = p
        self.header = StudentNode(-1, "", 0.0, self.max_level)
        self.level = 0

    def random_level(self) -> int:
        lvl = 0
        while random.random() < self.p and lvl < self.max_level:
            lvl += 1
        return lvl

    def insert_student(self, roll: int, name: str, marks: float):
        update = [None] * (self.max_level + 1)
        curr = self.header

        for i in range(self.level, -1, -1):
            while curr.forward[i] and curr.forward[i].roll < roll:
                curr = curr.forward[i]
            update[i] = curr

        curr = curr.forward[0]
        if curr and curr.roll == roll:
            curr.name = name
            curr.marks = marks
            print(f"Updated record for Roll No {roll}.")
            return

        lvl = self.random_level()
        if lvl > self.level:
            for i in range(self.level + 1, lvl + 1):
                update[i] = self.header
            self.level = lvl

        new_node = StudentNode(roll, name, marks, lvl)
        for i in range(lvl + 1):
            new_node.forward[i] = update[i].forward[i]
            update[i].forward[i] = new_node

    def search_student(self, roll: int):
        curr = self.header
        for i in range(self.level, -1, -1):
            while curr.forward[i] and curr.forward[i].roll < roll:
                curr = curr.forward[i]
        curr = curr.forward[0]
        if curr and curr.roll == roll:
            return curr
        return None

    def delete_student(self, roll: int) -> bool:
        update = [None] * (self.max_level + 1)
        curr = self.header

        for i in range(self.level, -1, -1):
            while curr.forward[i] and curr.forward[i].roll < roll:
                curr = curr.forward[i]
            update[i] = curr

        curr = curr.forward[0]
        if curr and curr.roll == roll:
            for i in range(self.level + 1):
                if update[i].forward[i] != curr:
                    break
                update[i].forward[i] = curr.forward[i]
            while self.level > 0 and self.header.forward[self.level] is None:
                self.level -= 1
            return True
        return False

    def display_all(self):
        curr = self.header.forward[0]
        print(f"\n{'Roll':<8} {'Name':<22} {'Marks':<8}")
        print("-" * 40)
        while curr:
            print(f"{curr.roll:<8} {curr.name:<22} {curr.marks:<8.2f}")
            curr = curr.forward[0]
        print("-" * 40)

if __name__ == "__main__":
    db = SkipListStudentDB()
    demo_records = [
        (201, "Aditya Kiran Kumbhar", 94.80),
        (202, "Ranveer Jadhav", 91.50),
        (203, "Ananya Deshpande", 88.40),
        (204, "Siddharth Kulkarni", 84.75),
        (205, "Tanvi Chavan", 96.20),
        (206, "Omkar Shinde", 79.60),
        (207, "Pranav Gaikwad", 86.10),
        (208, "Meera Patwardhan", 92.30),
        (209, "Rohan Bhosale", 81.90),
        (210, "Shruti Sawant", 89.45),
    ]
    for r, n, m in demo_records:
        db.insert_student(r, n, m)

    print("10 demo student records loaded successfully!")
    while True:
        print("\n===== Student Database using Skip List =====")
        print("1. Insert / Update Student")
        print("2. Search Student by Roll")
        print("3. Delete Student by Roll")
        print("4. Display All Students")
        print("5. Exit")
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            r = int(input("Enter Roll No: "))
            n = input("Enter Student Name: ")
            m = float(input("Enter Marks: "))
            db.insert_student(r, n, m)
        elif choice == "2":
            r = int(input("Enter Roll No to search: "))
            res = db.search_student(r)
            if res:
                print(f"Found -> Roll: {res.roll}, Name: {res.name}, Marks: {res.marks:.2f}")
            else:
                print("Student record not found.")
        elif choice == "3":
            r = int(input("Enter Roll No to delete: "))
            if db.delete_student(r):
                print(f"Record for Roll No {r} deleted successfully.")
            else:
                print("Student record not found.")
        elif choice == "4":
            db.display_all()
        elif choice == "5":
            print("Exiting Student Database.")
            break
        else:
            print("Invalid choice. Please try again.")
