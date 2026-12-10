
# ============================================================
# GOVERNMENT COLLEGE OF ENGINEERING, KARAD
# First Year (Sem - I) M. Tech. Computer Science and Engineering
# CS2110: Advanced Data Structures and Algorithms
# Student: Aditya Kiran Kumbhar
# PRN: 26261002
# EXPERIMENT 15: PARAMETERIZED VERTEX COVER
# BOUNDED SEARCH TREE ALGORITHM
# ============================================================

class VertexCover:

    def __init__(self, vertices=4, edges=None):
        self.vertices = vertices
        self.edges = edges if edges is not None else [
            (0, 1), (0, 2), (1, 2), (2, 3)
        ]
        self.k = 2
        self.solutions = []
        self.nodes_explored = 0

    def reset_results(self):
        self.solutions = []
        self.nodes_explored = 0

    def reset(self):
        self.vertices = 4
        self.edges = [
            (0, 1), (0, 2), (1, 2), (2, 3)
        ]
        self.k = 2
        self.reset_results()
        print("\nDefault graph restored successfully.")

    # --------------------------------------------------------
    # DISPLAY GRAPH
    # --------------------------------------------------------

    def display_graph(self):

        print("\n" + "=" * 55)
        print("CURRENT GRAPH")
        print("=" * 55)

        print("Vertices:", list(range(self.vertices)))
        print("Number of vertices:", self.vertices)
        print("Number of edges:", len(self.edges))

        print("\nEdges:")

        if self.edges:
            for u, v in self.edges:
                print("{} -- {}".format(u, v))
        else:
            print("No edges.")

        print("\nMaximum cover size k:", self.k)
        print("=" * 55)

    # --------------------------------------------------------
    # VERTEX MANAGEMENT
    # --------------------------------------------------------

    def add_vertex(self):

        new_vertex = self.vertices
        self.vertices += 1
        self.reset_results()

        print("\nVertex", new_vertex, "added successfully.")

    def remove_vertex(self):

        if self.vertices == 0:
            print("\nNo vertices available.")
            return

        vertex = self.read_integer(
            "Enter vertex ID to remove: ",
            0,
            self.vertices - 1
        )

        if vertex is None:
            return

        self.edges = [
            (u, v)
            for u, v in self.edges
            if u != vertex and v != vertex
        ]

        # Renumber remaining vertices.
        updated_edges = []

        for u, v in self.edges:

            new_u = u - 1 if u > vertex else u
            new_v = v - 1 if v > vertex else v

            updated_edges.append((new_u, new_v))

        self.edges = updated_edges
        self.vertices -= 1

        self.reset_results()

        print("\nVertex removed successfully.")
        print("Incident edges were also removed.")

    # --------------------------------------------------------
    # EDGE MANAGEMENT
    # --------------------------------------------------------

    def add_edge(self):

        if self.vertices < 2:
            print("\nAt least two vertices are required.")
            return

        print("\nAvailable vertices:", list(range(self.vertices)))

        u = self.read_integer(
            "Enter first vertex: ",
            0,
            self.vertices - 1
        )

        if u is None:
            return

        v = self.read_integer(
            "Enter second vertex: ",
            0,
            self.vertices - 1
        )

        if v is None:
            return

        if u == v:
            print("\nSelf-loops are not allowed.")
            return

        edge = (min(u, v), max(u, v))

        if edge in self.edges:
            print("\nThis edge already exists.")
            return

        self.edges.append(edge)
        self.reset_results()

        print("\nEdge", edge, "added successfully.")

    def remove_edge(self):

        if not self.edges:
            print("\nNo edges available.")
            return

        print("\nCurrent edges:")

        for i, edge in enumerate(self.edges):
            print(i, ":", edge)

        index = self.read_integer(
            "Enter edge index to remove: ",
            0,
            len(self.edges) - 1
        )

        if index is None:
            return

        removed = self.edges.pop(index)
        self.reset_results()

        print("\nEdge", removed, "removed successfully.")

    # --------------------------------------------------------
    # PARAMETER K MANAGEMENT
    # --------------------------------------------------------

    def update_k(self):

        value = self.read_integer(
            "Enter maximum allowed cover size k: ",
            0,
            self.vertices
        )

        if value is None:
            return

        self.k = value
        self.reset_results()

        print("\nParameter k updated to:", self.k)

    # --------------------------------------------------------
    # VALIDATE VERTEX COVER
    # --------------------------------------------------------

    def verify_cover(self, cover):

        selected = set(cover)

        for u, v in self.edges:

            if u not in selected and v not in selected:
                return False

        return True

    # --------------------------------------------------------
    # BOUNDED SEARCH TREE ALGORITHM
    # --------------------------------------------------------

    def solve_recursive(
        self,
        edges,
        k,
        chosen,
        depth=0,
        show_steps=True,
        find_all=False
    ):

        indent = "  " * depth

        self.nodes_explored += 1

        if show_steps:
            print(
                indent,
                "Search state:",
                "Remaining edges =", edges,
                "| Remaining k =", k,
                "| Chosen =", sorted(chosen)
            )

        # Base case: all edges are covered.
        if not edges:

            solution = sorted(chosen)

            if show_steps:
                print(
                    indent,
                    "All edges covered. Solution:",
                    solution
                )

            self.solutions.append(solution)

            if find_all:
                return False

            return True

        # No budget remains.
        if k <= 0:

            if show_steps:
                print(
                    indent,
                    "No budget left. This branch fails."
                )

            return False

        # Select one uncovered edge.
        u, v = edges[0]

        if show_steps:
            print(
                indent,
                "Choose uncovered edge",
                u,
                "--",
                v
            )

        # Branch 1: include vertex u.
        for vertex in (u, v):

            remaining = [
                edge
                for edge in edges
                if vertex not in edge
            ]

            if show_steps:
                print(
                    indent,
                    "Include vertex",
                    vertex
                )

                print(
                    indent,
                    "Remove incident edges:",
                    remaining
                )

            stop = self.solve_recursive(
                remaining,
                k - 1,
                chosen + [vertex],
                depth + 1,
                show_steps,
                find_all
            )

            if stop:
                return True

        return False

    # --------------------------------------------------------
    # RUN SEARCH
    # --------------------------------------------------------

    def run_search(self, show_steps=True, find_all=False):

        self.reset_results()

        print("\n" + "=" * 60)
        print("PARAMETERIZED VERTEX COVER")
        print("BOUNDED SEARCH TREE")
        print("=" * 60)

        print("Vertices:", list(range(self.vertices)))
        print("Edges:", self.edges)
        print("Maximum cover size k:", self.k)

        if not self.edges:

            print("\nGraph has no edges.")
            print("Empty vertex cover is a valid solution.")
            self.solutions.append([])
            self.display_results()
            return

        self.solve_recursive(
            self.edges.copy(),
            self.k,
            [],
            show_steps=show_steps,
            find_all=find_all
        )

        self.display_results()

    # --------------------------------------------------------
    # DISPLAY RESULTS
    # --------------------------------------------------------

    def display_results(self):

        print("\n" + "=" * 60)
        print("VERTEX COVER RESULTS")
        print("=" * 60)

        if self.solutions:

            print(
                "\nTotal solutions found:",
                len(self.solutions)
            )

            for i, solution in enumerate(self.solutions, 1):

                print(
                    "Solution {}: {} | Size: {}".format(
                        i,
                        solution,
                        len(solution)
                    )
                )

                print(
                    "Verification:",
                    "VALID" if self.verify_cover(solution)
                    else "INVALID"
                )

            best = min(self.solutions, key=len)

            print("\nSmallest cover found:", best)
            print("Minimum size among found solutions:", len(best))

        else:

            print("\nNo vertex cover of size <=", self.k, "exists.")

        print("\nSearch statistics:")
        print("Recursive search nodes explored:", self.nodes_explored)

        print("\nComplexity:")
        print("Time: O(2^k * (V + E))")
        print("Space: O(k) recursion depth, excluding graph storage")

        print("=" * 60)

    # --------------------------------------------------------
    # INPUT VALIDATION
    # --------------------------------------------------------

    @staticmethod
    def read_integer(message, minimum, maximum):

        while True:

            try:

                value = input(message).strip()

                if value.lower() == "cancel":
                    return None

                number = int(value)

                if minimum <= number <= maximum:
                    return number

                print(
                    "Enter a number between",
                    minimum,
                    "and",
                    maximum
                )

            except ValueError:
                print("Please enter a valid integer.")

            except (KeyboardInterrupt, EOFError):
                return None


# ============================================================
# MAIN MENU
# ============================================================

def read_choice():

    while True:

        try:

            value = input("\nEnter your choice: ").strip()

            if value.isdigit():
                return int(value)

            print("Enter a valid menu number.")

        except (KeyboardInterrupt, EOFError):
            return 0


def main():

    vc = VertexCover()

    while True:

        print("\n")
        print("=" * 65)
        print("GOVERNMENT COLLEGE OF ENGINEERING, KARAD")
        print("EXPERIMENT 15: PARAMETERIZED VERTEX COVER")
        print("BOUNDED SEARCH TREE ALGORITHM")
        print("=" * 65)

        print("1. Display graph")
        print("2. Add vertex")
        print("3. Remove vertex")
        print("4. Add edge")
        print("5. Remove edge")
        print("6. Change parameter k")
        print("7. Run detailed bounded search tree")
        print("8. Run search without detailed steps")
        print("9. Find all vertex covers within k")
        print("10. Display last search results")
        print("11. Restore default graph")
        print("12. Exit")

        choice = read_choice()

        if choice == 1:

            vc.display_graph()

        elif choice == 2:

            vc.add_vertex()

        elif choice == 3:

            vc.remove_vertex()

        elif choice == 4:

            vc.add_edge()

        elif choice == 5:

            vc.remove_edge()

        elif choice == 6:

            vc.update_k()

        elif choice == 7:

            vc.run_search(
                show_steps=True,
                find_all=False
            )

        elif choice == 8:

            vc.run_search(
                show_steps=False,
                find_all=False
            )

        elif choice == 9:

            vc.run_search(
                show_steps=True,
                find_all=True
            )

        elif choice == 10:

            if vc.nodes_explored:
                vc.display_results()
            else:
                print("\nNo search has been performed yet.")

        elif choice == 11:

            vc.reset()

        elif choice == 12:

            print("\nExperiment 15 completed successfully.")
            print("Thank you!")
            break

        elif choice == 0:

            print("\nProgram stopped safely.")
            break

        else:

            print("\nInvalid choice. Select between 1 and 12.")

        input("\nPress ENTER to continue...")


if __name__ == "__main__":

    try:
        main()

    except (KeyboardInterrupt, EOFError):
        print("\nProgram terminated safely.")
