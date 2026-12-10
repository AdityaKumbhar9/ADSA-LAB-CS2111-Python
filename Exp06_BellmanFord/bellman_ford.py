
# ============================================================
# GOVERNMENT COLLEGE OF ENGINEERING, KARAD
# First Year (Sem - I) M. Tech. Computer Science and Engineering
# CS2110: Advanced Data Structures and Algorithms
# Student: Aditya Kiran Kumbhar
# PRN: 26261002
# ============================================================

import math

STUDENT = "Aditya Kiran Kumbhar"
COLLEGE = "Government College of Engineering, Karad"

# ============================================================
# EXPERIMENT 6: BELLMAN-FORD CURRENCY ARBITRAGE DETECTION
# ============================================================

# Offline educational sample exchange rates
# Format: (Source Currency, Destination Currency, Exchange Rate)

CURRENCIES = ["INR", "USD", "EUR"]

RATES = [
    ("INR", "USD", 0.012),
    ("USD", "EUR", 0.92),
    ("EUR", "INR", 92.0)
]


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
    print("Experiment   : 6 - Bellman-Ford Currency Arbitrage")

    print("=" * 70)


# ============================================================
# DISPLAY CURRENCIES AND EXCHANGE RATES
# ============================================================

def display_network(currencies, rates):

    print("\nAVAILABLE CURRENCIES")
    print("-" * 65)

    for index, currency in enumerate(currencies):
        print(index, "-", currency)

    print("\nAVAILABLE EXCHANGE RATES")
    print("-" * 65)

    for source, destination, rate in rates:

        print(
            "1", source,
            "=",
            rate, destination
        )


# ============================================================
# ADD CUSTOM EXCHANGE RATE
# ============================================================

def add_exchange_rate(currencies, rates):

    print("\nADD NEW EXCHANGE RATE")
    print("-" * 65)

    for index, currency in enumerate(currencies):
        print(index, "-", currency)

    try:

        source = input("\nEnter source currency: ").strip().upper()

        destination = input("Enter destination currency: ").strip().upper()

        if source not in currencies or destination not in currencies:
            print("Invalid currency selection.")
            return

        if source == destination:
            print("Source and destination cannot be the same.")
            return

        rate = float(input("Enter exchange rate: "))

        if not math.isfinite(rate) or rate <= 0:
            print("Exchange rate must be a positive finite number.")
            return

        # Update an existing directed exchange rate or add a new one.
        for index, (a, b, old_rate) in enumerate(rates):

            if a == source and b == destination:

                rates[index] = (source, destination, rate)

                print("\nExchange rate updated successfully.")
                return

        rates.append((source, destination, rate))

        print("\nExchange rate added successfully.")

    except ValueError:

        print("Invalid input. Please enter a valid positive number.")


# ============================================================
# BELLMAN-FORD ALGORITHM
# ============================================================

def bellman_ford(currencies, rates):

    vertices = len(currencies)

    if vertices == 0:
        print("No currencies available.")
        return

    if not rates:
        print("No exchange rates available.")
        return

    edges = []

    for source, destination, rate in rates:

        if source not in currencies or destination not in currencies:
            print("Invalid currency in exchange-rate data.")
            return

        if not math.isfinite(rate) or rate <= 0:
            print("Invalid exchange rate.")
            return

        u = currencies.index(source)
        v = currencies.index(destination)

        # Convert exchange rate into logarithmic edge weight.
        weight = -math.log(rate)

        edges.append((u, v, weight, rate))

    # Initialize all currencies with zero distance.
    # This detects arbitrage cycles anywhere in the network.

    distance = [0.0] * vertices

    predecessor = [None] * vertices

    print("\nSTARTING BELLMAN-FORD ALGORITHM")
    print("=" * 70)

    print("\nEXCHANGE RATE DATA")

    for source, destination, rate in rates:

        print(
            source,
            "->",
            destination,
            "| Rate:",
            rate
        )

    print("\nCONVERTED EDGE WEIGHTS")

    for u, v, weight, rate in edges:

        print(
            currencies[u],
            "->",
            currencies[v],
            "| -log(rate):",
            round(weight, 6)
        )

    # --------------------------------------------------------
    # RELAXATION PROCESS
    # --------------------------------------------------------

    print("\nBELLMAN-FORD RELAXATION PROCESS")
    print("-" * 70)

    for step in range(vertices - 1):

        changed = False

        print("\nPASS", step + 1)

        for u, v, weight, rate in edges:

            new_distance = distance[u] + weight

            if new_distance < distance[v] - 1e-12:

                distance[v] = new_distance
                predecessor[v] = u

                changed = True

                print(
                    "Updated:",
                    currencies[v],
                    "| Previous currency:",
                    currencies[u],
                    "| New distance:",
                    round(distance[v], 6)
                )

            else:

                print(
                    "No update:",
                    currencies[u],
                    "->",
                    currencies[v]
                )

        if not changed:

            print("\nNo changes in this pass.")
            print("Stopping early.")

            break

    # --------------------------------------------------------
    # NEGATIVE CYCLE DETECTION
    # --------------------------------------------------------

    print("\n" + "=" * 70)
    print("ARBITRAGE DETECTION")
    print("=" * 70)

    arbitrage_edge = None

    for u, v, weight, rate in edges:

        if distance[u] + weight < distance[v] - 1e-12:

            arbitrage_edge = (u, v)
            break

    if arbitrage_edge:

        print("\nPOTENTIAL ARBITRAGE CYCLE DETECTED!")

        print(
            "Further improvement possible through:",
            currencies[arbitrage_edge[0]],
            "->",
            currencies[arbitrage_edge[1]]
        )

        # Attempt to reconstruct a negative cycle.

        cycle_vertex = arbitrage_edge[1]

        for _ in range(vertices):

            if predecessor[cycle_vertex] is None:
                break

            cycle_vertex = predecessor[cycle_vertex]

        if predecessor[cycle_vertex] is not None:

            cycle = [cycle_vertex]

            current = predecessor[cycle_vertex]

            while current != cycle_vertex and current is not None:

                cycle.append(current)
                current = predecessor[current]

                if len(cycle) > vertices:
                    break

            if current == cycle_vertex:

                cycle.append(cycle_vertex)
                cycle.reverse()

                print("\nDetected currency cycle:")

                print(
                    " -> ".join(
                        currencies[i] for i in cycle
                    )
                )

    else:

        print("\nNO ARBITRAGE CYCLE DETECTED.")

        print("No negative-weight cycle exists in the exchange network.")

    print("\nALGORITHM SUMMARY")
    print("-" * 70)

    print("Total currencies:", vertices)
    print("Total exchange connections:", len(edges))

    print("\nMethod:")
    print("1. Convert exchange rates using -log(rate).")
    print("2. Relax all edges V-1 times.")
    print("3. Check for further relaxation.")
    print("4. A reachable negative cycle indicates potential arbitrage.")

    print("\nNOTE:")
    print("This is an offline educational simulation.")
    print("Exchange rates are illustrative, not live financial rates.")
    print("It is not trading or investment advice.")

    print("\nBellman-Ford algorithm completed successfully.")


# ============================================================
# MAIN FUNCTION
# ============================================================

def main():

    display_information()

    while True:

        print("\nMAIN MENU")
        print("=" * 65)

        print("1. Display Currencies and Exchange Rates")
        print("2. Run Bellman-Ford Algorithm")
        print("3. Add Exchange Rate")
        print("4. Reset Sample Exchange Rates")
        print("0. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":

            display_network(CURRENCIES, RATES)

        elif choice == "2":

            bellman_ford(CURRENCIES, RATES)

        elif choice == "3":

            add_exchange_rate(CURRENCIES, RATES)

        elif choice == "4":

            RATES.clear()

            RATES.extend([
                ("INR", "USD", 0.012),
                ("USD", "EUR", 0.92),
                ("EUR", "INR", 92.0)
            ])

            print("\nSample exchange rates restored successfully.")

        elif choice == "0":

            print("\nThank you for using the program.")
            print("Developed by", STUDENT)

            break

        else:

            print("Invalid choice. Please enter 0, 1, 2, 3 or 4.")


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

        print("\nExperiment 6 execution finished.")

        try:
            input("Press ENTER to close...")

        except EOFError:
            pass
