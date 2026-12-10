
# ============================================================
# GOVERNMENT COLLEGE OF ENGINEERING, KARAD
# First Year (Sem - I) M. Tech. Computer Science and Engineering
# CS2110: Advanced Data Structures and Algorithms
# Student: Aditya Kiran Kumbhar
# PRN: 26261002
# EXPERIMENT 14: TRAVELLING SALESMAN PROBLEM
# HELD-KARP DYNAMIC PROGRAMMING
# ============================================================

import math


CITIES = [
    "GCOE Karad",
    "Karad Bus Stand",
    "Market Yard",
    "Malkapur"
]

DIST = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
]


class TravellingSalesman:

    def __init__(self):
        self.cities = CITIES.copy()
        self.dist = [row.copy() for row in DIST]
        self.best_route = []
        self.best_cost = None
        self.dp = {}
        self.start = 0

    def reset_results(self):
        self.best_route = []
        self.best_cost = None
        self.dp = {}

    def reset(self):
        self.cities = CITIES.copy()
        self.dist = [row.copy() for row in DIST]
        self.reset_results()
        print("\nDefault city network restored successfully.")

    # --------------------------------------------------------
    # DISPLAY CITIES AND DISTANCE MATRIX
    # --------------------------------------------------------

    def display_matrix(self):

        print("\n" + "=" * 65)
        print("CITY DISTANCE MATRIX")
        print("=" * 65)

        print("{:<5}".format("ID"), end="")

        for city in self.cities:
            print("{:>14}".format(city[:13]), end="")

        print()

        for i, city in enumerate(self.cities):

            print("{:<5}".format(i), end="")

            for distance in self.dist[i]:
                print("{:>14}".format(distance), end="")

            print()

        print("\nCity list:")

        for i, city in enumerate(self.cities):
            print("{} : {}".format(i, city))

        print("\nNote: Distances are illustrative costs.")
        print("=" * 65)

    # --------------------------------------------------------
    # CITY MANAGEMENT
    # --------------------------------------------------------

    def add_city(self):

        if len(self.cities) >= 15:
            print("\nMaximum 15 cities supported.")
            return

        name = input("\nEnter new city name: ").strip()

        if not name:
            print("\nCity name cannot be empty.")
            return

        if name in self.cities:
            print("\nThis city already exists.")
            return

        new_distances = []

        print("\nEnter distances from the new city to existing cities.")

        for city in self.cities:

            distance = self.read_nonnegative_number(
                "Distance to {}: ".format(city)
            )

            if distance is None:
                print("\nOperation cancelled.")
                return

            new_distances.append(distance)

        # Add a new column to existing rows.
        for i in range(len(self.dist)):
            self.dist[i].append(new_distances[i])

        # Add the new row.
        self.dist.append(new_distances + [0])

        self.cities.append(name)
        self.reset_results()

        print("\nCity added successfully.")

    def rename_city(self):

        self.display_cities_only()

        index = self.read_city_index(
            "\nEnter city ID to rename: "
        )

        if index is None:
            return

        new_name = input("Enter new city name: ").strip()

        if not new_name:
            print("\nCity name cannot be empty.")
            return

        if new_name in self.cities:
            print("\nThis city name already exists.")
            return

        self.cities[index] = new_name
        self.reset_results()

        print("\nCity renamed successfully.")

    def display_cities_only(self):

        print("\nAVAILABLE CITIES")

        for i, city in enumerate(self.cities):
            print("{} : {}".format(i, city))

    # --------------------------------------------------------
    # DISTANCE MANAGEMENT
    # --------------------------------------------------------

    def update_distance(self):

        self.display_cities_only()

        first = self.read_city_index(
            "\nEnter starting city ID: "
        )

        if first is None:
            return

        second = self.read_city_index(
            "Enter destination city ID: "
        )

        if second is None:
            return

        if first == second:
            print("\nDistance from a city to itself is always zero.")
            return

        distance = self.read_nonnegative_number(
            "Enter distance/cost: "
        )

        if distance is None:
            return

        self.dist[first][second] = distance
        self.dist[second][first] = distance

        self.reset_results()

        print("\nDistance updated successfully.")
        print("Both directions have been updated.")

    def read_nonnegative_number(self, message):

        while True:

            try:

                value = input(message).strip()

                if value.lower() == "cancel":
                    return None

                distance = float(value)

                if not math.isfinite(distance) or distance < 0:
                    print("Enter a finite non-negative number.")
                    continue

                return distance

            except ValueError:
                print("Please enter a valid numeric distance.")

            except (KeyboardInterrupt, EOFError):
                return None

    # --------------------------------------------------------
    # START CITY SELECTION
    # --------------------------------------------------------

    def select_start_city(self):

        self.display_cities_only()

        index = self.read_city_index(
            "\nEnter starting city ID: "
        )

        if index is not None:
            self.start = index
            self.reset_results()
            print("\nStarting city:", self.cities[index])

    def read_city_index(self, message):

        while True:

            try:

                value = input(message).strip()

                if value.lower() == "cancel":
                    return None

                index = int(value)

                if 0 <= index < len(self.cities):
                    return index

                print(
                    "Enter a city ID between 0 and {}.".format(
                        len(self.cities) - 1
                    )
                )

            except ValueError:
                print("Enter a valid integer city ID.")

            except (KeyboardInterrupt, EOFError):
                return None

    # --------------------------------------------------------
    # HELD-KARP DYNAMIC PROGRAMMING
    # --------------------------------------------------------

    def solve(self, show_steps=True):

        self.reset_results()

        n = len(self.cities)

        if n < 2:
            print("\nAt least two cities are required.")
            return

        if n > 15:
            print("\nMaximum 15 cities supported.")
            return

        start = self.start

        full_mask = (1 << n) - 1

        print("\n" + "=" * 65)
        print("HELD-KARP DYNAMIC PROGRAMMING")
        print("=" * 65)

        print("Number of cities:", n)
        print("Starting city:", self.cities[start])

        print("\nDP STATE:")
        print("dp[(mask, end)] = (minimum cost, previous city)")

        # Initial state: only the starting city is visited.
        self.dp[(1 << start, start)] = (0, None)

        if show_steps:
            print("\nInitial state:")
            print("dp[({}, {})] = (0, None)".format(
                bin(1 << start), start
            ))

        # Process all subsets of visited cities.
        for mask in range(1, full_mask + 1):

            if not (mask & (1 << start)):
                continue

            for end in range(n):

                if not (mask & (1 << end)):
                    continue

                state = self.dp.get((mask, end))

                if state is None:
                    continue

                current_cost, _ = state

                # Try visiting every unvisited city.
                for nxt in range(n):

                    if mask & (1 << nxt):
                        continue

                    new_mask = mask | (1 << nxt)

                    candidate = (
                        current_cost + self.dist[end][nxt]
                    )

                    old = self.dp.get((new_mask, nxt))

                    if old is None or candidate < old[0]:

                        self.dp[(new_mask, nxt)] = (
                            candidate,
                            end
                        )

                        if show_steps:
                            print(
                                "\nUpdate DP state:"
                            )

                            print(
                                "Visited:",
                                bin(new_mask)
                            )

                            print(
                                "Route:",
                                self.cities[end],
                                "->",
                                self.cities[nxt]
                            )

                            print(
                                "New minimum cost:",
                                candidate
                            )

        # Find the minimum cost of returning to start.
        best = float("inf")
        last = None

        print("\nRETURN TO STARTING CITY")
        print("-" * 50)

        for end in range(n):

            if end == start:
                continue

            state = self.dp.get((full_mask, end))

            if state is None:
                continue

            tour_cost = (
                state[0] + self.dist[end][start]
            )

            print(
                "Return from {} to {} : {}".format(
                    self.cities[end],
                    self.cities[start],
                    tour_cost
                )
            )

            if tour_cost < best:
                best = tour_cost
                last = end

        if last is None:
            print("\nNo complete tour found.")
            return

        # ----------------------------------------------------
        # RECONSTRUCT OPTIMAL ROUTE
        # ----------------------------------------------------

        path = []
        mask = full_mask
        end = last

        while end != start:

            path.append(end)

            previous = self.dp[(mask, end)][1]

            mask ^= (1 << end)
            end = previous

        path.reverse()

        self.best_route = [start] + path + [start]
        self.best_cost = best

        self.display_results()

    # --------------------------------------------------------
    # DISPLAY OPTIMAL TOUR
    # --------------------------------------------------------

    def display_results(self):

        if not self.best_route:
            print("\nRun the algorithm first.")
            return

        print("\n" + "=" * 65)
        print("OPTIMAL TRAVELLING SALESMAN TOUR")
        print("=" * 65)

        route_names = [
            self.cities[i]
            for i in self.best_route
        ]

        print("\nBest route:")

        print(" -> ".join(route_names))

        print("\nRoute details:")

        for i in range(len(self.best_route) - 1):

            first = self.best_route[i]
            second = self.best_route[i + 1]

            print(
                "{} -> {} : {}".format(
                    self.cities[first],
                    self.cities[second],
                    self.dist[first][second]
                )
            )

        print("\nMinimum tour cost:", self.best_cost)

        print("\nAlgorithm complexity:")
        print("Time  : O(n^2 * 2^n)")
        print("Space : O(n * 2^n)")

        print("\nNote: Distances are illustrative costs,")
        print("not actual road distances.")

        print("=" * 65)

    # --------------------------------------------------------
    # DISPLAY DP STATES
    # --------------------------------------------------------

    def display_dp_states(self):

        if not self.dp:
            print("\nRun the algorithm first.")
            return

        print("\nHELD-KARP DP TABLE")
        print("-" * 65)

        for (mask, end), (cost, previous) in sorted(
            self.dp.items(),
            key=lambda item: (item[0][0], item[0][1])
        ):

            previous_name = (
                self.cities[previous]
                if previous is not None
                else "None"
            )

            print(
                "Mask: {:>6} | End: {:<22} | Cost: {:>10} | Previous: {}".format(
                    bin(mask),
                    self.cities[end],
                    cost,
                    previous_name
                )
            )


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

    tsp = TravellingSalesman()

    while True:

        print("\n")
        print("=" * 65)
        print("GOVERNMENT COLLEGE OF ENGINEERING, KARAD")
        print("EXPERIMENT 14: TRAVELLING SALESMAN PROBLEM")
        print("HELD-KARP DYNAMIC PROGRAMMING")
        print("=" * 65)

        print("1. Display cities and distance matrix")
        print("2. Add a new city")
        print("3. Rename a city")
        print("4. Update distance between cities")
        print("5. Select starting city")
        print("6. Run detailed Held-Karp algorithm")
        print("7. Run algorithm without detailed steps")
        print("8. Display DP states")
        print("9. Display optimal tour")
        print("10. Restore default sample")
        print("11. Exit")

        choice = read_choice()

        if choice == 1:

            tsp.display_matrix()

        elif choice == 2:

            tsp.add_city()

        elif choice == 3:

            tsp.rename_city()

        elif choice == 4:

            tsp.update_distance()

        elif choice == 5:

            tsp.select_start_city()

        elif choice == 6:

            tsp.solve(show_steps=True)

        elif choice == 7:

            tsp.solve(show_steps=False)

        elif choice == 8:

            tsp.display_dp_states()

        elif choice == 9:

            tsp.display_results()

        elif choice == 10:

            tsp.reset()

        elif choice == 11:

            print("\nExperiment 14 completed successfully.")
            print("Thank you!")
            break

        elif choice == 0:

            print("\nProgram stopped safely.")
            break

        else:

            print("\nInvalid choice. Select between 1 and 11.")

        input("\nPress ENTER to continue...")


if __name__ == "__main__":

    try:
        main()

    except (KeyboardInterrupt, EOFError):
        print("\nProgram terminated safely.")
