
# ============================================================
# GOVERNMENT COLLEGE OF ENGINEERING, KARAD
# First Year (Sem - I) M. Tech. Computer Science and Engineering
# CS2110: Advanced Data Structures and Algorithms
# Student: Aditya Kiran Kumbhar
# PRN: 26261002
# ============================================================

from collections import deque

STUDENT = "Aditya Kiran Kumbhar"
COLLEGE = "Government College of Engineering, Karad"

# ============================================================
# EXPERIMENT 7: EDMONDS-KARP MAXIMUM FLOW AND MINIMUM CUT
# ============================================================

N = 6

# Capacity matrix of the offline demonstration network

CAP = [
    [0, 16, 13, 0, 0, 0],
    [0, 0, 10, 12, 0, 0],
    [0, 4, 0, 0, 14, 0],
    [0, 0, 9, 0, 0, 20],
    [0, 0, 0, 7, 0, 4],
    [0, 0, 0, 0, 0, 0]
]

SOURCE = 0
SINK = 5


# ============================================================
# DISPLAY STUDENT INFORMATION
# ============================================================

def display_information():

    print("=" * 70)
    print("       GOVERNMENT COLLEGE OF ENGINEERING, KARAD")
    print("=" * 70)

    print("Student Name : Aditya Kiran Kumbhar")
    print("PRN          : 26261002")
    print("Department   : Computer Science and Engineering")
    print("Programme    : M. Tech.")
    print("Year         : First Year")
    print("Semester     : I")
    print("Subject      : Advanced Data Structures and Algorithms")
    print("Subject Code : CS2110")
    print("Experiment   : 7 - Edmonds-Karp Maximum Flow and Minimum Cut")

    print("=" * 70)


# ============================================================
# DISPLAY NETWORK
# ============================================================

def display_network():

    print("\nOFFLINE SIX-NODE FLOW NETWORK")
    print("-" * 70)

    print("Source Node:", SOURCE)
    print("Sink Node  :", SINK)

    print("\nCAPACITY CONNECTIONS")
    print("-" * 70)

    for u in range(N):

        for v in range(N):

            if CAP[u][v] > 0:

                print(
                    "Node", u,
                    "-> Node", v,
                    "| Capacity:", CAP[u][v]
                )


# ============================================================
# BFS TO FIND AUGMENTING PATH
# ============================================================

def bfs(residual, source, sink, parent):

    visited = [False] * N

    queue = deque([source])

    visited[source] = True
    parent[source] = -1

    print("\nBFS SEARCH:")

    while queue:

        u = queue.popleft()

        print("Visiting node:", u)

        for v in range(N):

            if not visited[v] and residual[u][v] > 0:

                visited[v] = True
                parent[v] = u

                queue.append(v)

                print(
                    "  Discovered node:",
                    v,
                    "| Residual capacity:",
                    residual[u][v]
                )

                if v == sink:
                    print("  Sink node reached.")
                    return True, visited

    print("No augmenting path found.")

    return False, visited


# ============================================================
# DISPLAY RESIDUAL GRAPH
# ============================================================

def display_residual_graph(residual):

    print("\nRESIDUAL CAPACITY GRAPH")
    print("-" * 70)

    for u in range(N):

        for v in range(N):

            if residual[u][v] > 0:

                print(
                    u,
                    "->",
                    v,
                    "| Remaining capacity:",
                    residual[u][v]
                )


# ============================================================
# EDMONDS-KARP MAXIMUM FLOW ALGORITHM
# ============================================================

def edmonds_karp():

    residual = [row[:] for row in CAP]

    parent = [-1] * N

    max_flow = 0
    step = 0

    print("\nSTARTING EDMONDS-KARP ALGORITHM")
    print("=" * 70)

    print("Source:", SOURCE)
    print("Sink:", SINK)

    while True:

        found, _ = bfs(
            residual,
            SOURCE,
            SINK,
            parent
        )

        if not found:
            break

        step += 1

        # Find augmenting path and bottleneck capacity

        path = []

        current = SINK

        bottleneck = float("inf")

        while current != SOURCE:

            previous = parent[current]

            path.append(current)

            bottleneck = min(
                bottleneck,
                residual[previous][current]
            )

            current = previous

        path.append(SOURCE)

        path.reverse()

        print("\n" + "-" * 70)

        print("AUGMENTING PATH", step)

        print("Path:", " -> ".join(map(str, path)))

        print("Bottleneck Capacity:", bottleneck)

        # Update residual capacities

        current = SINK

        print("\nUPDATING RESIDUAL CAPACITIES:")

        while current != SOURCE:

            previous = parent[current]

            print(
                "Edge:",
                previous,
                "->",
                current
            )

            print(
                "Previous forward capacity:",
                residual[previous][current]
            )

            print(
                "Previous reverse capacity:",
                residual[current][previous]
            )

            residual[previous][current] -= bottleneck

            residual[current][previous] += bottleneck

            print(
                "Updated forward capacity:",
                residual[previous][current]
            )

            print(
                "Updated reverse capacity:",
                residual[current][previous]
            )

            current = previous

        max_flow += bottleneck

        print("\nFlow after step", step, "=", max_flow)

        display_residual_graph(residual)

    # ========================================================
    # MINIMUM CUT CALCULATION
    # ========================================================

    print("\n" + "=" * 70)
    print("MAXIMUM FLOW AND MINIMUM CUT RESULT")
    print("=" * 70)

    # Find nodes reachable from source in final residual graph

    _, reachable = bfs(
        residual,
        SOURCE,
        SINK,
        parent
    )

    source_side = [
        i for i in range(N) if reachable[i]
    ]

    sink_side = [
        i for i in range(N) if not reachable[i]
    ]

    minimum_cut = []

    for u in range(N):

        for v in range(N):

            if reachable[u] and not reachable[v] and CAP[u][v] > 0:

                minimum_cut.append(
                    (u, v, CAP[u][v])
                )

    print("\nMAXIMUM FLOW =", max_flow)

    print("\nSOURCE SIDE OF MINIMUM CUT:")
    print(source_side)

    print("\nSINK SIDE OF MINIMUM CUT:")
    print(sink_side)

    print("\nMINIMUM CUT EDGES:")

    for u, v, capacity in minimum_cut:

        print(
            u,
            "->",
            v,
            "| Capacity:",
            capacity
        )

    cut_capacity = sum(
        capacity for u, v, capacity in minimum_cut
    )

    print("\nMINIMUM CUT CAPACITY =", cut_capacity)

    print("\nVERIFICATION:")

    if max_flow == cut_capacity:

        print("Maximum Flow = Minimum Cut Capacity")
        print("Max-flow min-cut theorem verified successfully.")

    else:

        print("Verification failed.")

    print("\nEdmonds-Karp algorithm completed successfully.")


# ============================================================
# MAIN FUNCTION
# ============================================================

def main():

    display_information()

    while True:

        print("\nMAIN MENU")
        print("=" * 70)

        print("1. Display Flow Network")
        print("2. Run Edmonds-Karp Algorithm")
        print("3. Display Original Capacity Matrix")
        print("0. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":

            display_network()

        elif choice == "2":

            edmonds_karp()

        elif choice == "3":

            print("\nORIGINAL CAPACITY MATRIX")
            print("-" * 70)

            for row in CAP:
                print(row)

        elif choice == "0":

            print("\nThank you for using the program.")
            print("Developed by", STUDENT)

            break

        else:

            print("Invalid choice. Enter 0, 1, 2 or 3.")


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

        print("\nExperiment 7 execution finished.")

        try:
            input("Press ENTER to close...")

        except EOFError:
            pass
