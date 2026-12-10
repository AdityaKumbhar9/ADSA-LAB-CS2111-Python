
# ============================================================
# GOVERNMENT COLLEGE OF ENGINEERING, KARAD
# First Year (Sem - I) M. Tech. Computer Science and Engineering
# CS2110: Advanced Data Structures and Algorithms
# Student: Aditya Kiran Kumbhar
# PRN: 26261002
# ============================================================

import heapq

STUDENT = "Aditya Kiran Kumbhar"
COLLEGE = "Government College of Engineering, Karad"

# ============================================================
# EXPERIMENT 5: DIJKSTRA'S SHORTEST PATH ALGORITHM
# ============================================================

# Offline educational sample network

NAMES = [
    "GCOE Karad",
    "Karad Bus Stand",
    "Market Yard",
    "Malkapur",
    "Karad Railway Station"
]

# Road format: (source, destination, distance/cost)

ROADS = [
    (0, 1, 4),
    (0, 2, 3),
    (1, 2, 2),
    (1, 3, 5),
    (2, 3, 7),
    (2, 4, 6),
    (3, 4, 4)
]


# ============================================================
# CREATE GRAPH
# ============================================================

def create_graph(vertices, roads):

    graph = [[] for _ in range(vertices)]

    for u, v, weight in roads:

        if not (0 <= u < vertices and 0 <= v < vertices):
            raise ValueError("Invalid vertex in road.")

        if weight < 0:
            raise ValueError("Negative road weights are not allowed.")

        graph[u].append((v, weight))
        graph[v].append((u, weight))

    return graph


# ============================================================
# DIJKSTRA'S SHORTEST PATH ALGORITHM
# ============================================================

def dijkstra(graph, source, destination):

    vertices = len(graph)

    distance = [float("inf")] * vertices
    previous = [None] * vertices

    visited = [False] * vertices

    distance[source] = 0

    priority_queue = [(0, source)]

    step = 0

    print("\nSTARTING DIJKSTRA'S ALGORITHM")
    print("-" * 65)

    while priority_queue:

        current_distance, current = heapq.heappop(priority_queue)

        if visited[current]:
            continue

        visited[current] = True

        step += 1

        print("\nSTEP", step)
        print("Visiting:", NAMES[current])
        print("Current shortest distance:", current_distance)

        if current == destination:
            print("Destination reached.")
            break

        for neighbour, weight in graph[current]:

            if not visited[neighbour]:

                new_distance = current_distance + weight

                print("\nChecking neighbour:", NAMES[neighbour])
                print("Road cost:", weight)

                if new_distance < distance[neighbour]:

                    distance[neighbour] = new_distance
                    previous[neighbour] = current

                    heapq.heappush(
                        priority_queue,
                        (new_distance, neighbour)
                    )

                    print("Updated shortest distance:", new_distance)
                    print("Previous location:", NAMES[current])

                else:

                    print("No shorter route found.")

    # ========================================================
    # DISPLAY SHORTEST ROUTE
    # ========================================================

    print("\n" + "=" * 65)
    print("DIJKSTRA SHORTEST ROUTE RESULT")
    print("=" * 65)

    if distance[destination] == float("inf"):

        print("\nNo route exists between selected locations.")
        return

    path = []

    current = destination

    while current is not None:

        path.append(current)
        current = previous[current]

    path.reverse()

    print("\nSource:", NAMES[source])
    print("Destination:", NAMES[destination])

    print("\nShortest route:")

    for index, vertex in enumerate(path):

        if index == 0:
            print(NAMES[vertex])

        else:
            print("   |")
            print("   v")
            print(NAMES[vertex])

    print("\nRoute summary:")
    print(" -> ".join(NAMES[i] for i in path))

    print("\nTotal demonstration distance/cost:", distance[destination])

    print("Total locations visited:", len(path))
    print("Total road connections:", len(path) - 1)

    print("\nDijkstra's algorithm completed successfully.")

    print("\nNOTE:")
    print("These are illustrative local weights,")
    print("not live GPS distances or traffic information.")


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
    print("Experiment   : 5 - Dijkstra's Shortest Path Algorithm")

    print("=" * 65)


# ============================================================
# DISPLAY NETWORK
# ============================================================

def display_network():

    print("\nOFFLINE KARAD SAMPLE NETWORK")
    print("-" * 65)

    print("\nNETWORK LOCATIONS:")

    for index, name in enumerate(NAMES):

        print(index, "-", name)

    print("\nAVAILABLE ROAD CONNECTIONS:")

    for u, v, weight in ROADS:

        print(
            NAMES[u],
            "<-->",
            NAMES[v],
            "| Cost:",
            weight
        )


# ============================================================
# MAIN FUNCTION
# ============================================================

def main():

    display_information()

    graph = create_graph(len(NAMES), ROADS)

    display_network()

    while True:

        print("\nMENU")
        print("-" * 65)

        print("1. Find Shortest Route")
        print("2. Display Network")
        print("0. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":

            print("\nSELECT SOURCE AND DESTINATION")
            print("-" * 65)

            try:

                source_input = input(
                    "Enter source node (0-4, default 0): "
                ).strip()

                destination_input = input(
                    "Enter destination node (0-4, default 4): "
                ).strip()

                source = int(source_input) if source_input else 0

                destination = (
                    int(destination_input)
                    if destination_input else 4
                )

                if not (
                    0 <= source < len(NAMES)
                    and 0 <= destination < len(NAMES)
                ):

                    print("Invalid node. Please select between 0 and 4.")
                    continue

                print("\nSelected source:", NAMES[source])
                print("Selected destination:", NAMES[destination])

                dijkstra(graph, source, destination)

            except ValueError:

                print("Please enter valid integer node numbers.")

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

        print("\nExperiment 5 execution finished.")

        try:
            input("Press ENTER to close...")

        except EOFError:
            pass
