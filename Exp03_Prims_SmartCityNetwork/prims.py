
# ============================================================
# GOVERNMENT COLLEGE OF ENGINEERING, KARAD
# First Year (Sem - I) M. Tech. Computer Science and Engineering
# CS2110: Advanced Data Structures and Algorithms
# Student: Aditya Kiran Kumbhar
# PRN: 26261002
# ============================================================

import heapq
import sys


STUDENT = "Aditya Kiran Kumbhar"
COLLEGE = "Government College of Engineering, Karad"

# Offline educational sample network
# Edge format: (source, destination, connection_cost)

CITIES = [
    "GCOE Karad",
    "Karad Bus Stand",
    "Market Yard",
    "Malkapur",
    "Karad Railway Station"
]

EDGES = [
    (0, 1, 4),
    (0, 2, 3),
    (1, 2, 2),
    (1, 3, 5),
    (2, 3, 7),
    (2, 4, 6),
    (3, 4, 4)
]


def create_graph(vertices, edges):
    """Create an undirected weighted graph."""

    graph = [[] for _ in range(vertices)]

    for source, destination, cost in edges:
        if not (0 <= source < vertices and
                0 <= destination < vertices):
            raise ValueError("Invalid vertex in edge.")

        if cost < 0:
            raise ValueError("Negative edge cost is not allowed.")

        graph[source].append((cost, destination))
        graph[destination].append((cost, source))

    return graph


def prim_mst(graph, start):
    """Calculate MST using Prim's algorithm."""

    vertices = len(graph)

    if vertices == 0:
        print("Graph is empty.")
        return

    if not (0 <= start < vertices):
        print("Invalid starting vertex.")
        return

    visited = [False] * vertices

    # Heap stores: (cost, current_vertex, parent_vertex)
    priority_queue = [(0, start, -1)]

    selected_edges = []
    total_cost = 0
    step = 0

    print("\nSTARTING PRIM'S ALGORITHM")
    print("-" * 65)

    while priority_queue and len(selected_edges) < vertices - 1:

        cost, current, parent = heapq.heappop(priority_queue)

        if visited[current]:
            print("Skipping already visited:", CITIES[current])
            continue

        visited[current] = True

        if parent == -1:
            print("\nStarting vertex:", CITIES[current])

        else:
            step += 1
            total_cost += cost

            selected_edges.append(
                (parent, current, cost)
            )

            print("\nSTEP", step)
            print("Selected connection:")
            print(CITIES[parent], "->", CITIES[current])
            print("Connection cost:", cost)
            print("Running total:", total_cost)

        print("\nChecking neighbouring vertices:")

        for edge_cost, neighbour in graph[current]:

            if not visited[neighbour]:

                print(
                    "  Neighbour:",
                    CITIES[neighbour],
                    "| Cost:",
                    edge_cost
                )

                heapq.heappush(
                    priority_queue,
                    (edge_cost, neighbour, current)
                )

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

    print("\nPrim's algorithm completed successfully.")


# ============================================================
# STUDENT INFORMATION DISPLAY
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
    print("Experiment   : 3 - Prim's Minimum Spanning Tree")
    print("=" * 65)


def main():

    display_information()

    print("\nLOCAL SAMPLE NETWORK")
    print("-" * 65)

    for index, city in enumerate(CITIES):
        print(index, "-", city)

    print("\nAvailable network connections:")

    for source, destination, cost in EDGES:
        print(
            CITIES[source],
            "<-->",
            CITIES[destination],
            "| Cost:",
            cost
        )

    graph = create_graph(len(CITIES), EDGES)

    while True:

        print("\nMENU")
        print("1. Start Prim's Algorithm")
        print("2. Display Network")
        print("0. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":

            try:
                start = input(
                    "Enter starting vertex (0-4, default 0): "
                ).strip()

                if start == "":
                    start_vertex = 0
                else:
                    start_vertex = int(start)

                if not (0 <= start_vertex < len(CITIES)):
                    print("Invalid vertex. Please select 0 to 4.")
                    continue

                prim_mst(graph, start_vertex)

            except ValueError:
                print("Please enter a valid integer.")

        elif choice == "2":

            print("\nNETWORK VERTICES:")

            for i, city in enumerate(CITIES):
                print(i, city)

            print("\nNETWORK EDGES:")

            for u, v, cost in EDGES:
                print(CITIES[u], "<-->", CITIES[v], cost)

        elif choice == "0":

            print("\nThank you for using the program.")
            print("Developed by", STUDENT)
            break

        else:
            print("Invalid choice. Enter 0, 1 or 2.")


if __name__ == "__main__":

    try:
        main()

    except KeyboardInterrupt:
        print("\nProgram stopped safely.")

    except Exception as error:
        print("\nUNEXPECTED ERROR:")
        print(type(error).__name__, ":", error)

    finally:
        print("\nExperiment 3 execution finished.")

        try:
            input("Press ENTER to close...")
        except EOFError:
            pass
