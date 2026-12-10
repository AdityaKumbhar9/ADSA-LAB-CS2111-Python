
# ============================================================
# GOVERNMENT COLLEGE OF ENGINEERING, KARAD
# First Year (Sem - I) M. Tech. Computer Science and Engineering
# CS2110: Advanced Data Structures and Algorithms
# Student: Aditya Kiran Kumbhar
# PRN: 26261002
# EXPERIMENT 8: DYNAMIC EDMONDS-KARP MAXIMUM FLOW
# ============================================================

from collections import deque
from copy import deepcopy
import sys
import traceback


STUDENT = "Aditya Kiran Kumbhar"

DEFAULT_NAMES = [
    "Karad Supply Depot",
    "Storage A",
    "Storage B",
    "Distribution Hub",
    "Hospital A",
    "Hospital B"
]

DEFAULT_EDGES = [
    (0, 1, 10),
    (0, 2, 10),
    (1, 2, 2),
    (1, 3, 4),
    (1, 4, 8),
    (2, 4, 9),
    (3, 5, 10),
    (4, 3, 6),
    (4, 5, 10)
]


class FlowNetwork:

    def __init__(self, names=None, edges=None, source=0, sink=None):

        self.names = list(names or [])
        self.capacity = {}

        self.source = source if self.names else None
        self.sink = (
            sink if sink is not None
            else (len(self.names) - 1 if self.names else None)
        )

        for u, v, cap in edges or []:
            self.add_edge(u, v, cap)

    @property
    def size(self):
        return len(self.names)

    # --------------------------------------------------------
    # VALIDATION
    # --------------------------------------------------------

    def validate_vertex(self, vertex):

        if not isinstance(vertex, int):
            raise ValueError("Location number must be an integer.")

        if vertex < 0 or vertex >= self.size:
            raise ValueError("Invalid location number.")

    def validate_capacity(self, capacity):

        if not isinstance(capacity, int) or capacity <= 0:
            raise ValueError("Capacity must be a positive whole number.")

    # --------------------------------------------------------
    # LOCATION MANAGEMENT
    # --------------------------------------------------------

    def add_vertex(self, name):

        name = name.strip()

        if not name:
            raise ValueError("Location name cannot be empty.")

        if any(n.casefold() == name.casefold() for n in self.names):
            raise ValueError("Location already exists.")

        old_size = self.size

        self.names.append(name)

        new_index = self.size - 1

        if old_size == 0:
            self.source = 0
            self.sink = 0

        elif old_size == 1 and self.source == self.sink:
            self.sink = new_index

        return new_index

    def rename_vertex(self, vertex, new_name):

        self.validate_vertex(vertex)

        new_name = new_name.strip()

        if not new_name:
            raise ValueError("Location name cannot be empty.")

        for i, name in enumerate(self.names):

            if i != vertex and name.casefold() == new_name.casefold():
                raise ValueError("Another location has this name.")

        self.names[vertex] = new_name

    def remove_vertex(self, vertex):

        self.validate_vertex(vertex)

        old_source = self.source
        old_sink = self.sink

        self.names.pop(vertex)

        updated_capacity = {}

        for (u, v), cap in self.capacity.items():

            if u == vertex or v == vertex:
                continue

            new_u = u - 1 if u > vertex else u
            new_v = v - 1 if v > vertex else v

            updated_capacity[(new_u, new_v)] = cap

        self.capacity = updated_capacity

        if self.size == 0:
            self.source = None
            self.sink = None
            return

        def adjust(index):

            if index is None or index == vertex:
                return None

            return index - 1 if index > vertex else index

        self.source = adjust(old_source)
        self.sink = adjust(old_sink)

        if self.source is None:
            self.source = 0

        if self.sink is None:
            self.sink = self.size - 1

        if self.source == self.sink and self.size > 1:
            self.sink = self.size - 1

    # --------------------------------------------------------
    # CONNECTION MANAGEMENT
    # --------------------------------------------------------

    def add_edge(self, u, v, capacity):

        self.validate_vertex(u)
        self.validate_vertex(v)
        self.validate_capacity(capacity)

        if u == v:
            raise ValueError("Self-connections are not allowed.")

        self.capacity[(u, v)] = capacity

    def edit_edge(self, u, v, capacity):

        self.validate_vertex(u)
        self.validate_vertex(v)
        self.validate_capacity(capacity)

        if (u, v) not in self.capacity:
            raise ValueError("Connection does not exist.")

        self.capacity[(u, v)] = capacity

    def remove_edge(self, u, v):

        self.validate_vertex(u)
        self.validate_vertex(v)

        if (u, v) not in self.capacity:
            raise ValueError("Connection does not exist.")

        del self.capacity[(u, v)]

    def set_source_sink(self, source, sink):

        self.validate_vertex(source)
        self.validate_vertex(sink)

        if source == sink:
            raise ValueError(
                "Source and destination must be different."
            )

        self.source = source
        self.sink = sink

    # --------------------------------------------------------
    # CAPACITY MATRIX
    # --------------------------------------------------------

    def matrix(self):

        result = [
            [0 for _ in range(self.size)]
            for _ in range(self.size)
        ]

        for (u, v), capacity in self.capacity.items():
            result[u][v] = capacity

        return result

    # --------------------------------------------------------
    # DISPLAY LOCATIONS
    # --------------------------------------------------------

    def display_locations(self):

        print("\nNETWORK LOCATIONS")
        print("-" * 72)

        if not self.names:
            print("No locations available.")
            return

        for i, name in enumerate(self.names):

            tags = []

            if i == self.source:
                tags.append("SOURCE")

            if i == self.sink:
                tags.append("DESTINATION")

            suffix = " [" + " / ".join(tags) + "]" if tags else ""

            print(f"{i}. {name}{suffix}")

    # --------------------------------------------------------
    # DISPLAY CONNECTIONS
    # --------------------------------------------------------

    def display_edges(self):

        print("\nNETWORK CONNECTIONS")
        print("-" * 72)

        if not self.capacity:
            print("No connections available.")
            return

        for (u, v), cap in sorted(self.capacity.items()):

            print(
                f"{self.names[u]} -> {self.names[v]} "
                f"| Capacity: {cap}"
            )

    # --------------------------------------------------------
    # DISPLAY MATRIX
    # --------------------------------------------------------

    def display_matrix(self, matrix=None, title="CAPACITY MATRIX"):

        if matrix is None:
            matrix = self.matrix()

        print("\n" + title)
        print("-" * 72)

        if not self.names:
            print("No locations available.")
            return

        width = max(
            10,
            max(len(name) for name in self.names) + 3
        )

        print(
            "".ljust(width)
            + "".join(f"{i:>{width}}" for i in range(self.size))
        )

        for i, row in enumerate(matrix):

            print(
                f"{self.names[i]:<{width}}"
                + "".join(f"{value:>{width}}" for value in row)
            )

    # --------------------------------------------------------
    # BREADTH-FIRST SEARCH
    # --------------------------------------------------------

    def bfs(self, residual, parent, show_steps=False):

        visited = [False] * self.size

        queue = deque([self.source])

        visited[self.source] = True

        parent[:] = [-1] * self.size

        if show_steps:
            print("\nBREADTH-FIRST SEARCH (BFS)")
            print("-" * 72)

        while queue:

            u = queue.popleft()

            if show_steps:
                print("\nVisiting:", self.names[u])

            for v in range(self.size):

                if not visited[v] and residual[u][v] > 0:

                    visited[v] = True
                    parent[v] = u

                    queue.append(v)

                    if show_steps:

                        print(
                            "  Discovered:",
                            self.names[v],
                            "| Residual capacity:",
                            residual[u][v]
                        )

        if show_steps:

            if visited[self.sink]:
                print("\nDestination reached:", self.names[self.sink])

            else:
                print("\nNo more augmenting paths available.")

        return visited[self.sink], visited

    # --------------------------------------------------------
    # EDMONDS-KARP MAXIMUM FLOW
    # --------------------------------------------------------

    def run_edmonds_karp(self, verbose=True):

        if self.size < 2:
            raise ValueError(
                "At least two locations are required."
            )

        if (
            self.source is None
            or self.sink is None
            or self.source == self.sink
        ):
            raise ValueError(
                "Please select different source and destination locations."
            )

        original = self.matrix()

        residual = deepcopy(original)

        parent = [-1] * self.size

        total_flow = 0

        paths = []

        if verbose:

            print("\nSTARTING EDMONDS-KARP ALGORITHM")
            print("=" * 72)

            print("Source:", self.names[self.source])
            print("Destination:", self.names[self.sink])

            print("\nInitial residual network created.")

        # Find augmenting paths until BFS cannot find another path.

        while True:

            found, _ = self.bfs(
                residual,
                parent,
                show_steps=verbose
            )

            if not found:
                break

            path = []

            current = self.sink

            bottleneck = float("inf")

            # Calculate bottleneck capacity.

            while current != self.source:

                previous = parent[current]

                if previous == -1:
                    raise RuntimeError(
                        "Unable to reconstruct augmenting path."
                    )

                path.append(current)

                bottleneck = min(
                    bottleneck,
                    residual[previous][current]
                )

                current = previous

            path.append(self.source)

            path.reverse()

            bottleneck = int(bottleneck)

            if verbose:

                print("\n" + "=" * 72)

                print("AUGMENTING PATH:", len(paths) + 1)

                print("\nSelected route:")

                print(
                    " -> ".join(
                        self.names[node] for node in path
                    )
                )

                print("\nBottleneck capacity:", bottleneck)

                print("\nUPDATING RESIDUAL CAPACITIES")
                print("-" * 72)

            updates = []

            current = self.sink

            # Update forward and reverse residual capacities.

            while current != self.source:

                previous = parent[current]

                forward_before = residual[previous][current]

                reverse_before = residual[current][previous]

                residual[previous][current] -= bottleneck

                residual[current][previous] += bottleneck

                updates.append({
                    "from": previous,
                    "to": current,
                    "forward_before": forward_before,
                    "forward_after": residual[previous][current],
                    "reverse_before": reverse_before,
                    "reverse_after": residual[current][previous]
                })

                if verbose:

                    print(
                        "\nConnection:",
                        self.names[previous],
                        "->",
                        self.names[current]
                    )

                    print(
                        "Forward capacity:",
                        forward_before,
                        "->",
                        residual[previous][current]
                    )

                    print(
                        "Reverse capacity:",
                        reverse_before,
                        "->",
                        residual[current][previous]
                    )

                current = previous

            total_flow += bottleneck

            paths.append({
                "nodes": path,
                "flow": bottleneck,
                "updates": updates
            })

            if verbose:

                print("\nFlow in this path:", bottleneck)

                print("Total distributed flow:", total_flow)

                self.display_matrix(
                    residual,
                    "UPDATED RESIDUAL CAPACITY MATRIX"
                )

        # ----------------------------------------------------
        # MINIMUM CUT
        # ----------------------------------------------------

        _, reachable = self.bfs(
            residual,
            parent,
            show_steps=False
        )

        source_side = [
            i for i in range(self.size)
            if reachable[i]
        ]

        sink_side = [
            i for i in range(self.size)
            if not reachable[i]
        ]

        minimum_cut = []

        for u in range(self.size):

            for v in range(self.size):

                if (
                    reachable[u]
                    and not reachable[v]
                    and original[u][v] > 0
                ):

                    minimum_cut.append(
                        (u, v, original[u][v])
                    )

        minimum_cut_capacity = sum(
            capacity
            for u, v, capacity in minimum_cut
        )

        result = {
            "maximum_flow": total_flow,
            "paths": paths,
            "residual": residual,
            "source_side": source_side,
            "sink_side": sink_side,
            "minimum_cut": minimum_cut,
            "minimum_cut_capacity": minimum_cut_capacity,
            "verified": total_flow == minimum_cut_capacity
        }

        if verbose:
            self.display_results(result)

        return result

    # --------------------------------------------------------
    # DISPLAY FINAL RESULTS
    # --------------------------------------------------------

    def display_results(self, result):

        print("\n" + "=" * 72)

        print("FINAL OXYGEN SUPPLY NETWORK RESULTS")

        print("=" * 72)

        print(
            "\nMAXIMUM OXYGEN FLOW:",
            result["maximum_flow"]
        )

        print("\nSOURCE SIDE OF MINIMUM CUT")

        for node in result["source_side"]:
            print("-", self.names[node])

        print("\nDESTINATION SIDE OF MINIMUM CUT")

        for node in result["sink_side"]:
            print("-", self.names[node])

        print("\nMINIMUM CUT CONNECTIONS")

        print("-" * 72)

        if result["minimum_cut"]:

            for u, v, capacity in result["minimum_cut"]:

                print(
                    self.names[u],
                    "->",
                    self.names[v],
                    "| Capacity:",
                    capacity
                )

        else:
            print("No minimum cut connections.")

        print(
            "\nMINIMUM CUT CAPACITY:",
            result["minimum_cut_capacity"]
        )

        print("\nMAX-FLOW MIN-CUT THEOREM VERIFICATION")

        print("-" * 72)

        print(
            "Maximum Flow =",
            result["maximum_flow"]
        )

        print(
            "Minimum Cut =",
            result["minimum_cut_capacity"]
        )

        if result["verified"]:

            print("\nMaximum Flow = Minimum Cut")

            print(
                "Max-Flow Min-Cut Theorem verified successfully."
            )

        else:

            print("Verification failed.")

        print("\nTotal augmenting paths:", len(result["paths"]))

        print("\nEdmonds-Karp algorithm completed successfully.")


# ============================================================
# INPUT FUNCTIONS
# ============================================================

def read_int(prompt, minimum=None, maximum=None):

    while True:

        try:

            value = int(input(prompt).strip())

            if minimum is not None and value < minimum:

                print("Value must be at least", minimum)
                continue

            if maximum is not None and value > maximum:

                print("Value must not exceed", maximum)
                continue

            return value

        except ValueError:

            print("Invalid input. Enter a whole number.")


def read_vertex(network, prompt):

    if network.size == 0:
        raise ValueError("No locations are available.")

    network.display_locations()

    return read_int(
        prompt,
        minimum=0,
        maximum=network.size - 1
    )


def pause():

    try:
        input("\nPress ENTER to continue...")

    except EOFError:
        pass


# ============================================================
# STUDENT INFORMATION
# ============================================================

def display_information():

    print("=" * 72)

    print("       GOVERNMENT COLLEGE OF ENGINEERING, KARAD")

    print("=" * 72)

    print("Student Name : Aditya Kiran Kumbhar")
    print("PRN          : 26261002")
    print("Department   : Computer Science and Engineering")
    print("Programme    : M. Tech.")
    print("Year         : First Year")
    print("Semester     : I")
    print("Subject      : Advanced Data Structures and Algorithms")
    print("Subject Code : CS2110")
    print("Experiment   : 8 - Dynamic Edmonds-Karp Maximum Flow")

    print("=" * 72)


# ============================================================
# DYNAMIC NETWORK EDITING MENU
# ============================================================

def edit_network_menu(network):

    while True:

        print("\nNETWORK EDITING MENU")
        print("=" * 72)

        print("1. Add a location")
        print("2. Rename a location")
        print("3. Remove a location")
        print("4. Add a connection")
        print("5. Edit connection capacity")
        print("6. Delete a connection")
        print("7. Change source and destination")
        print("8. Display current network")
        print("0. Back to main menu")

        choice = input("\nEnter your choice: ").strip()

        try:

            if choice == "1":

                name = input("Enter location name: ")

                index = network.add_vertex(name)

                print(
                    "\nLocation added successfully. Index:",
                    index
                )

            elif choice == "2":

                vertex = read_vertex(
                    network,
                    "Enter location number: "
                )

                name = input("Enter new location name: ")

                network.rename_vertex(vertex, name)

                print("\nLocation renamed successfully.")

            elif choice == "3":

                vertex = read_vertex(
                    network,
                    "Enter location number to remove: "
                )

                print(
                    "Selected location:",
                    network.names[vertex]
                )

                confirm = input(
                    "Are you sure? (y/n): "
                ).strip().lower()

                if confirm == "y":

                    network.remove_vertex(vertex)

                    print("\nLocation removed successfully.")

                else:

                    print("Operation cancelled.")

            elif choice == "4":

                u = read_vertex(
                    network,
                    "Enter starting location number: "
                )

                v = read_vertex(
                    network,
                    "Enter destination location number: "
                )

                capacity = read_int(
                    "Enter connection capacity: ",
                    minimum=1
                )

                network.add_edge(u, v, capacity)

                print("\nConnection added successfully.")

            elif choice == "5":

                u = read_vertex(
                    network,
                    "Enter starting location number: "
                )

                v = read_vertex(
                    network,
                    "Enter destination location number: "
                )

                capacity = read_int(
                    "Enter new capacity: ",
                    minimum=1
                )

                network.edit_edge(u, v, capacity)

                print("\nConnection capacity updated.")

            elif choice == "6":

                u = read_vertex(
                    network,
                    "Enter starting location number: "
                )

                v = read_vertex(
                    network,
                    "Enter destination location number: "
                )

                network.remove_edge(u, v)

                print("\nConnection deleted successfully.")

            elif choice == "7":

                source = read_vertex(
                    network,
                    "Select source location: "
                )

                sink = read_vertex(
                    network,
                    "Select destination location: "
                )

                network.set_source_sink(source, sink)

                print("\nSource and destination updated.")

            elif choice == "8":

                network.display_locations()

                network.display_edges()

                network.display_matrix()

                pause()

            elif choice == "0":

                return

            else:

                print("Invalid choice. Try again.")

        except (ValueError, IndexError) as error:

            print("\nOperation failed:", error)


# ============================================================
# LOAD DEFAULT NETWORK
# ============================================================

def load_default_network():

    return FlowNetwork(
        names=DEFAULT_NAMES,
        edges=DEFAULT_EDGES,
        source=0,
        sink=5
    )


# ============================================================
# MAIN MENU
# ============================================================

def main():

    network = load_default_network()

    display_information()

    while True:

        print("\nMAIN MENU")
        print("=" * 72)

        print("1. Display Oxygen Supply Network")
        print("2. Run Edmonds-Karp Algorithm")
        print("3. Display Original Capacity Matrix")
        print("4. Edit Network Dynamically")
        print("5. Display Source and Destination")
        print("6. Reset Default Network")
        print("0. Exit")

        choice = input("\nEnter your choice: ").strip()

        try:

            if choice == "1":

                network.display_locations()

                network.display_edges()

                pause()

            elif choice == "2":

                result = network.run_edmonds_karp(
                    verbose=True
                )

                pause()

            elif choice == "3":

                network.display_matrix()

                pause()

            elif choice == "4":

                edit_network_menu(network)

            elif choice == "5":

                network.display_locations()

                pause()

            elif choice == "6":

                confirm = input(
                    "Reset all changes? (y/n): "
                ).strip().lower()

                if confirm == "y":

                    network = load_default_network()

                    print("\nDefault network restored successfully.")

                else:

                    print("\nReset cancelled.")

                pause()

            elif choice == "0":

                print("\nThank you for using the program.")

                print("Developed by", STUDENT)

                break

            else:

                print("\nInvalid choice. Enter 0 to 6.")

        except (ValueError, RuntimeError, IndexError) as error:

            print("\nUnable to complete operation:", error)

            pause()


# ============================================================
# PROGRAM EXECUTION
# ============================================================

def run_application():

    try:

        main()

    except KeyboardInterrupt:

        print("\n\nProgram stopped safely by the user.")

    except EOFError:

        print("\nInput stream closed. Program terminated safely.")

    except Exception as error:

        print("\nUNEXPECTED PROGRAM ERROR")

        print(type(error).__name__, ":", error)

        traceback.print_exc()

    finally:

        print("\nExperiment 8 execution finished.")

        try:

            if sys.stdin is not None and sys.stdin.isatty():

                input("Press ENTER to close the program...")

        except (EOFError, KeyboardInterrupt):

            pass


if __name__ == "__main__":

    run_application()
