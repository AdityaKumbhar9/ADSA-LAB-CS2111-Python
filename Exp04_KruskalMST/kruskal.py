
# ============================================================
# GOVERNMENT COLLEGE OF ENGINEERING, KARAD
# First Year (Sem - I) M. Tech. Computer Science and Engineering
# CS2110: Advanced Data Structures and Algorithms
# Student: Aditya Kiran Kumbhar
# PRN: 26261002
# ============================================================

STUDENT = "Aditya Kiran Kumbhar"
COLLEGE = "Government College of Engineering, Karad"

# ============================================================
# EXPERIMENT 4: KRUSKAL'S MINIMUM SPANNING TREE ALGORITHM
# ============================================================

# Offline educational sample network

CITIES = [
    "GCOE Karad",
    "Karad Bus Stand",
    "Market Yard",
    "Malkapur",
    "Karad Railway Station"
]

# Edge format: (source, destination, connection_cost)

EDGES = [
    (0, 1, 4),
    (0, 2, 3),
    (1, 2, 2),
    (1, 3, 5),
    (2, 3, 7),
    (2, 4, 6),
    (3, 4, 4)
]


# ============================================================
# DISJOINT SET (UNION-FIND) DATA STRUCTURE
# ============================================================

class DisjointSet:

    def __init__(self, vertices):
        self.parent = list(range(vertices))
        self.rank = [0] * vertices

    def find(self, vertex):
        if self.parent[vertex] != vertex:
            self.parent[vertex] = self.find(
                self.parent[vertex]
            )

        return self.parent[vertex]

    def union(self, u, v):

        root_u = self.find(u)
        root_v = self.find(v)

        if root_u == root_v:
            return False

        if self.rank[root_u] < self.rank[root_v]:
            self.parent[root_u] = root_v

        elif self.rank[root_u] > self.rank[root_v]:
            self.parent[root_v] = root_u

        else:
            self.parent[root_v] = root_u
            self.rank[root_u] += 1

        return True


# ============================================================
# KRUSKAL'S MINIMUM SPANNING TREE ALGORITHM
# ============================================================

def kruskal_mst(vertices, edges):

    if vertices == 0:
        print("Graph is empty.")
        return

    sorted_edges = sorted(edges, key=lambda edge: edge[2])

    ds = DisjointSet(vertices)

    selected_edges = []
    total_cost = 0
    step = 0

    print("\nSTARTING KRUSKAL'S ALGORITHM")
    print("-" * 65)

    print("\nSorting edges in ascending order of cost:")

    for u, v, cost in sorted_edges:
        print(
            CITIES[u],
            "<-->",
            CITIES[v],
            "| Cost:",
            cost
        )

    print("\nPROCESSING EDGES")
    print("-" * 65)

    for u, v, cost in sorted_edges:

        if ds.find(u) != ds.find(v):

            ds.union(u, v)

            selected_edges.append((u, v, cost))

            total_cost += cost
            step += 1

            print("\nSTEP", step)
            print("Selected connection:")
            print(CITIES[u], "<-->", CITIES[v])
            print("Connection cost:", cost)
            print("Running total:", total_cost)

        else:

            print("\nSkipping connection:")
            print(CITIES[u], "<-->", CITIES[v])
            print("Reason: Adding this edge would create a cycle.")

        if len(selected_edges) == vertices - 1:
            break

    print("\n" + "=" * 65)
    print("FINAL MINIMUM SPANNING TREE")
    print("=" * 65)

    if len(selected_edges) != vertices - 1:
        print("ERROR: Graph is disconnected.")
        print("A complete spanning tree cannot be formed.")
        return

    print("\nSelected MST connections:")

    for number, (u, v, cost) in enumerate(
        selected_edges, start=1
    ):

        print(
            number,
            ".",
            CITIES[u],
            "<-->",
            CITIES[v],
            "| Cost:",
            cost
        )

    print("\nTotal MST cost:", total_cost)
    print("Total vertices:", vertices)
    print("Total selected edges:", len(selected_edges))

    print("\nKruskal's algorithm completed successfully.")


# ============================================================
# DISPLAY STUDENT INFORMATION
# ============================================================

def display_information():

    print("=" * 65)
    print("       GOVERNMENT COLLEGE OF ENGINEERING, KARAD")
    print("=" * 65)

    print("Student Name : Aditya Kiran Kumbhar")
    print("PRN          : 26261002")
    print("Department   : Computer Science and Engineering")
    print("Programme    : M. Tech.")
    print("Year         : First Year")
    print("Semester     : I")
    print("Subject      : Advanced Data Structures and Algorithms")
    print("Subject Code : CS2110")
    print("Experiment   : 4 - Kruskal's Minimum Spanning Tree")

    print("=" * 65)


# ============================================================
# DISPLAY NETWORK INFORMATION
# ============================================================

def display_network():

    print("\nLOCAL SAMPLE NETWORK")
    print("-" * 65)

    print("\nNETWORK VERTICES:")

    for index, city in enumerate(CITIES):
        print(index, "-", city)

    print("\nAVAILABLE NETWORK CONNECTIONS:")

    for source, destination, cost in EDGES:

        print(
            CITIES[source],
            "<-->",
            CITIES[destination],
            "| Cost:",
            cost
        )


# ============================================================
# MAIN FUNCTION
# ============================================================

def main():

    display_information()

    display_network()

    while True:

        print("\nMENU")
        print("-" * 65)
        print("1. Start Kruskal's Algorithm")
        print("2. Display Network")
        print("0. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":

            kruskal_mst(
                len(CITIES),
                EDGES
            )

        elif choice == "2":

            display_network()

        elif choice == "0":

            print("\nThank you for using the program.")
            print("Developed by", STUDENT)
            break

        else:

            print("Invalid choice. Enter 0, 1 or 2.")


# ============================================================
# PROGRAM EXECUTION
# ============================================================

if __name__ == "__main__":

    try:
        main()

    except KeyboardInterrupt:
        print("\nProgram stopped safely.")

    except Exception as error:
        print("\nUNEXPECTED ERROR:")
        print(type(error).__name__, ":", error)

    finally:

        print("\nExperiment 4 execution finished.")

        try:
            input("Press ENTER to close...")
        except EOFError:
            pass
