
# ============================================================
# GOVERNMENT COLLEGE OF ENGINEERING, KARAD
# First Year (Sem - I) M. Tech. Computer Science and Engineering
# CS2110: Advanced Data Structures and Algorithms
# Student: Aditya Kiran Kumbhar
# PRN: 26261002
# EXPERIMENT 9: 0/1 KNAPSACK USING DYNAMIC PROGRAMMING
# ============================================================

import sys
import traceback


DEFAULT_ITEMS = [
    ("Laptop", 3, 4),
    ("Books", 2, 3),
    ("Toolkit", 4, 5),
    ("Water Bottle", 1, 2)
]

DEFAULT_CAPACITY = 5


# ============================================================
# KNAPSACK CLASS
# ============================================================

class Knapsack:

    def __init__(self, items=None, capacity=0):

        self.items = list(items or [])
        self.capacity = capacity

        self.validate_all()

    @property
    def size(self):
        return len(self.items)

    # --------------------------------------------------------
    # VALIDATION
    # --------------------------------------------------------

    def validate_capacity(self, capacity):

        if not isinstance(capacity, int) or capacity < 0:
            raise ValueError(
                "Capacity must be a non-negative whole number."
            )

    def validate_item(self, name, weight, value, ignore_index=None):

        name = name.strip()

        if not name:
            raise ValueError("Item name cannot be empty.")

        if not isinstance(weight, int) or weight <= 0:
            raise ValueError("Item weight must be a positive whole number.")

        if not isinstance(value, int) or value < 0:
            raise ValueError("Item value must be a non-negative whole number.")

        for index, item in enumerate(self.items):

            if index == ignore_index:
                continue

            if item[0].casefold() == name.casefold():
                raise ValueError("An item with this name already exists.")

        return name

    def validate_all(self):

        self.validate_capacity(self.capacity)

        names = set()

        for name, weight, value in self.items:

            if not name.strip():
                raise ValueError("Invalid item name.")

            if weight <= 0:
                raise ValueError("Item weights must be positive.")

            if value < 0:
                raise ValueError("Item values cannot be negative.")

            if name.casefold() in names:
                raise ValueError("Duplicate item names are not allowed.")

            names.add(name.casefold())

    # --------------------------------------------------------
    # ADD ITEM
    # --------------------------------------------------------

    def add_item(self, name, weight, value):

        name = self.validate_item(name, weight, value)

        self.items.append((name, weight, value))

        return len(self.items) - 1

    # --------------------------------------------------------
    # EDIT ITEM
    # --------------------------------------------------------

    def edit_item(self, index, name, weight, value):

        self.validate_index(index)

        name = self.validate_item(
            name,
            weight,
            value,
            ignore_index=index
        )

        self.items[index] = (name, weight, value)

    # --------------------------------------------------------
    # DELETE ITEM
    # --------------------------------------------------------

    def delete_item(self, index):

        self.validate_index(index)

        return self.items.pop(index)

    # --------------------------------------------------------
    # VALIDATE ITEM INDEX
    # --------------------------------------------------------

    def validate_index(self, index):

        if not isinstance(index, int):
            raise ValueError("Item number must be an integer.")

        if index < 0 or index >= self.size:
            raise ValueError("Invalid item number.")

    # --------------------------------------------------------
    # CHANGE CAPACITY
    # --------------------------------------------------------

    def set_capacity(self, capacity):

        self.validate_capacity(capacity)

        self.capacity = capacity

    # --------------------------------------------------------
    # DISPLAY ITEMS
    # --------------------------------------------------------

    def display_items(self):

        print("\nAVAILABLE ITEMS")
        print("=" * 78)

        if not self.items:

            print("No items available.")
            return

        print(
            f"{'No.':<6}"
            f"{'Item Name':<25}"
            f"{'Weight':<15}"
            f"{'Value':<15}"
        )

        print("-" * 78)

        for index, (name, weight, value) in enumerate(self.items):

            print(
                f"{index:<6}"
                f"{name:<25}"
                f"{weight:<15}"
                f"{value:<15}"
            )

        print("-" * 78)

        print("Total items:", self.size)
        print("Knapsack capacity:", self.capacity)

    # --------------------------------------------------------
    # DYNAMIC PROGRAMMING ALGORITHM
    # --------------------------------------------------------

    def solve(self, verbose=True):

        n = self.size
        capacity = self.capacity

        # Create DP table.

        dp = [
            [0] * (capacity + 1)
            for _ in range(n + 1)
        ]

        if verbose:

            print("\nSTARTING 0/1 KNAPSACK ALGORITHM")

            print("=" * 78)

            print("Number of items:", n)
            print("Knapsack capacity:", capacity)

            print("\nINITIAL DP TABLE")

            self.display_dp_table(dp)

        # ----------------------------------------------------
        # BUILD DP TABLE
        # ----------------------------------------------------

        for i in range(1, n + 1):

            name, weight, value = self.items[i - 1]

            if verbose:

                print("\n" + "=" * 78)

                print("PROCESSING ITEM:", name)

                print("Weight:", weight)
                print("Value:", value)

                print("\nDP CALCULATIONS")

                print("-" * 78)

            for w in range(capacity + 1):

                # Option 1: Do not select current item.

                exclude = dp[i - 1][w]

                # Option 2: Select current item if it fits.

                if weight <= w:

                    include = (
                        value + dp[i - 1][w - weight]
                    )

                    dp[i][w] = max(
                        exclude,
                        include
                    )

                    if verbose:

                        print(
                            f"Capacity {w}: "
                            f"Exclude = {exclude}, "
                            f"Include = {include}, "
                            f"Best = {dp[i][w]}"
                        )

                else:

                    dp[i][w] = exclude

                    if verbose:

                        print(
                            f"Capacity {w}: "
                            f"Item does not fit, "
                            f"Best = {dp[i][w]}"
                        )

            if verbose:

                print("\nDP ROW AFTER:", name)

                print(dp[i])

        # ----------------------------------------------------
        # BACKTRACKING TO FIND SELECTED ITEMS
        # ----------------------------------------------------

        if verbose:

            print("\n" + "=" * 78)

            print("BACKTRACKING")

            print("-" * 78)

        w = capacity

        selected = []

        for i in range(n, 0, -1):

            name, weight, value = self.items[i - 1]

            if dp[i][w] != dp[i - 1][w]:

                selected.append(
                    (name, weight, value)
                )

                if verbose:

                    print(
                        "Selected:",
                        name,
                        "| Weight:",
                        weight,
                        "| Value:",
                        value
                    )

                w -= weight

            elif verbose:

                print("Not selected:", name)

        selected.reverse()

        # ----------------------------------------------------
        # CALCULATE TOTAL WEIGHT AND VALUE
        # ----------------------------------------------------

        total_weight = sum(
            item[1] for item in selected
        )

        total_value = sum(
            item[2] for item in selected
        )

        maximum_value = dp[n][capacity]

        result = {
            "dp": dp,
            "selected": selected,
            "total_weight": total_weight,
            "total_value": total_value,
            "maximum_value": maximum_value,
            "capacity": capacity,
            "remaining_capacity": capacity - total_weight
        }

        if verbose:

            self.display_results(result)

        return result

    # --------------------------------------------------------
    # DISPLAY DP TABLE
    # --------------------------------------------------------

    def display_dp_table(self, dp):

        print("\nDYNAMIC PROGRAMMING TABLE")

        print("-" * 78)

        capacity = self.capacity

        print(
            f"{'Item':<22}"
            + "".join(
                f"{w:>6}"
                for w in range(capacity + 1)
            )
        )

        print("-" * 78)

        print(
            f"{'No Item':<22}"
            + "".join(
                f"{value:>6}"
                for value in dp[0]
            )
        )

        for i, row in enumerate(dp[1:], 1):

            name = self.items[i - 1][0]

            print(
                f"{name[:21]:<22}"
                + "".join(
                    f"{value:>6}"
                    for value in row
                )
            )

        print("-" * 78)

    # --------------------------------------------------------
    # DISPLAY FINAL RESULTS
    # --------------------------------------------------------

    def display_results(self, result):

        print("\n" + "=" * 78)

        print("FINAL KNAPSACK RESULTS")

        print("=" * 78)

        print("\nKNAPSACK CAPACITY:", result["capacity"])

        print("\nSELECTED ITEMS")

        print("-" * 78)

        if result["selected"]:

            print(
                f"{'Item':<25}"
                f"{'Weight':<15}"
                f"{'Value':<15}"
            )

            for name, weight, value in result["selected"]:

                print(
                    f"{name:<25}"
                    f"{weight:<15}"
                    f"{value:<15}"
                )

        else:

            print("No items selected.")

        print("\nTOTAL WEIGHT:", result["total_weight"])

        print("MAXIMUM TOTAL VALUE:", result["maximum_value"])

        print(
            "REMAINING CAPACITY:",
            result["remaining_capacity"]
        )

        print("\nVERIFICATION")

        print("-" * 78)

        if (
            result["total_weight"] <= result["capacity"]
            and result["total_value"] == result["maximum_value"]
        ):

            print("Capacity constraint satisfied.")

            print("Selected item values verified.")

            print("0/1 Knapsack solution calculated successfully.")

        else:

            print("Solution verification failed.")

        print("\nDYNAMIC PROGRAMMING TABLE")

        self.display_dp_table(result["dp"])

        print("\nAlgorithm execution completed successfully.")


# ============================================================
# INPUT FUNCTIONS
# ============================================================

def read_int(prompt, minimum=None):

    while True:

        try:

            value = int(input(prompt).strip())

            if minimum is not None and value < minimum:

                print("Value must be at least", minimum)

                continue

            return value

        except ValueError:

            print("Invalid input. Enter a whole number.")


def read_item_index(knapsack):

    if knapsack.size == 0:

        raise ValueError("No items are available.")

    knapsack.display_items()

    return read_int(
        "\nEnter item number: ",
        minimum=0
    ) if knapsack.size == 1 else read_bounded_index(knapsack)


def read_bounded_index(knapsack):

    while True:

        index = read_int(
            "\nEnter item number: ",
            minimum=0
        )

        if index < knapsack.size:
            return index

        print("Invalid item number.")


def read_new_item():

    print("\nENTER ITEM DETAILS")

    name = input("Item name: ")

    weight = read_int(
        "Item weight: ",
        minimum=1
    )

    value = read_int(
        "Item value: ",
        minimum=0
    )

    return name, weight, value


def pause():

    try:

        input("\nPress ENTER to continue...")

    except EOFError:

        pass


# ============================================================
# ITEM MANAGEMENT MENU
# ============================================================

def item_management_menu(knapsack):

    while True:

        print("\nITEM MANAGEMENT MENU")

        print("=" * 78)

        print("1. Add new item")
        print("2. Edit existing item")
        print("3. Delete item")
        print("4. Display all items")
        print("0. Back to main menu")

        choice = input("\nEnter your choice: ").strip()

        try:

            if choice == "1":

                name, weight, value = read_new_item()

                index = knapsack.add_item(
                    name,
                    weight,
                    value
                )

                print(
                    "\nItem added successfully. Item number:",
                    index
                )

            elif choice == "2":

                index = read_item_index(knapsack)

                print("\nSelected item:", knapsack.items[index])

                name, weight, value = read_new_item()

                knapsack.edit_item(
                    index,
                    name,
                    weight,
                    value
                )

                print("\nItem updated successfully.")

            elif choice == "3":

                index = read_item_index(knapsack)

                print("\nSelected item:", knapsack.items[index])

                confirm = input(
                    "Delete this item? (y/n): "
                ).strip().lower()

                if confirm == "y":

                    deleted = knapsack.delete_item(index)

                    print("\nDeleted item:", deleted[0])

                else:

                    print("Operation cancelled.")

            elif choice == "4":

                knapsack.display_items()

                pause()

            elif choice == "0":

                return

            else:

                print("Invalid choice.")

        except (ValueError, IndexError) as error:

            print("\nOperation failed:", error)


# ============================================================
# RESET DEFAULT DATA
# ============================================================

def reset_default():

    return Knapsack(
        items=DEFAULT_ITEMS,
        capacity=DEFAULT_CAPACITY
    )


# ============================================================
# MAIN MENU
# ============================================================

def main():

    knapsack = reset_default()

    print("=" * 78)

    print("GOVERNMENT COLLEGE OF ENGINEERING, KARAD")

    print("=" * 78)

    print("Student Name : Aditya Kiran Kumbhar")

    print("PRN          : 26261002")

    print("Programme    : M. Tech. Computer Science and Engineering")

    print("Semester     : I")

    print("Subject Code : CS2110")

    print("Experiment   : 9 - 0/1 Knapsack using Dynamic Programming")

    print("=" * 78)

    while True:

        print("\nMAIN MENU")

        print("=" * 78)

        print("1. Display Available Items")

        print("2. Run 0/1 Knapsack Algorithm")

        print("3. Display DP Table")

        print("4. Manage Items Dynamically")

        print("5. Change Knapsack Capacity")

        print("6. Reset Default Items")

        print("0. Exit")

        choice = input("\nEnter your choice: ").strip()

        try:

            if choice == "1":

                knapsack.display_items()

                pause()

            elif choice == "2":

                knapsack.solve(verbose=True)

                pause()

            elif choice == "3":

                result = knapsack.solve(verbose=False)

                knapsack.display_dp_table(result["dp"])

                pause()

            elif choice == "4":

                item_management_menu(knapsack)

            elif choice == "5":

                print(
                    "\nCurrent capacity:",
                    knapsack.capacity
                )

                capacity = read_int(
                    "Enter new knapsack capacity: ",
                    minimum=0
                )

                knapsack.set_capacity(capacity)

                print("\nCapacity updated successfully.")

                pause()

            elif choice == "6":

                confirm = input(
                    "Reset all items and capacity? (y/n): "
                ).strip().lower()

                if confirm == "y":

                    knapsack = reset_default()

                    print("\nDefault data restored successfully.")

                else:

                    print("\nReset cancelled.")

                pause()

            elif choice == "0":

                print("\nThank you for using the program.")

                print("Developed by", "Aditya Kiran Kumbhar")

                break

            else:

                print("\nInvalid choice. Enter 0 to 6.")

        except (ValueError, IndexError) as error:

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

        print("\nExperiment 9 execution finished.")

        try:

            if sys.stdin is not None and sys.stdin.isatty():

                input("Press ENTER to close the program...")

        except (EOFError, KeyboardInterrupt):

            pass


if __name__ == "__main__":

    run_application()
