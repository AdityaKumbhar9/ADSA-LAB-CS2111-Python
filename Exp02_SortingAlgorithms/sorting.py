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


def bubble_sort(values):
    data = values[:]
    print("\nBUBBLE SORT: Initial array:", data)

    for i in range(len(data) - 1):
        swapped = False
        print("\nPASS", i + 1)

        for j in range(len(data) - 1 - i):
            print("Compare", data[j], "and", data[j + 1])

            if data[j] > data[j + 1]:
                data[j], data[j + 1] = data[j + 1], data[j]
                swapped = True
                print("Swap:", data)

        print("Array after pass:", data)

        if not swapped:
            print("No swaps in this pass. Array is sorted.")
            break

    return data


def partition(data, low, high):
    pivot = data[high]
    i = low - 1

    print("\nPartition range:", low, "to", high, "| Pivot:", pivot)

    for j in range(low, high):
        print("Compare", data[j], "with pivot", pivot)

        if data[j] <= pivot:
            i += 1
            data[i], data[j] = data[j], data[i]
            print("Move smaller/equal value left:", data)

    data[i + 1], data[high] = data[high], data[i + 1]
    print("Pivot placed at index", i + 1, ":", data)

    return i + 1


def quick_sort(data, low, high):
    if low < high:
        pivot_index = partition(data, low, high)
        quick_sort(data, low, pivot_index - 1)
        quick_sort(data, pivot_index + 1, high)
    return data


def read_numbers():
    raw = input(
        "Enter integers separated by spaces (ENTER NUMBERS): "
    ).strip()

    if not raw:
        return [34, 12, 7, 89, 45, 23]

    try:
        values = [int(item) for item in raw.split()]
        if not values:
            raise ValueError
        return values
    except ValueError:
        print("Invalid input. Using the default sample array.")
        return [34, 12, 7, 89, 45, 23]


def main():
    print("=" * 72)
    print("EXPERIMENT 2: SORTING ALGORITHMS")
    print("Government College of Engineering, Karad")
    print("First Year (Sem - I) M. Tech. Computer Science and Engineering")
    print("CS2110: Advanced Data Structures and Algorithms")
    print("Student:", STUDENT_NAME, "| PRN:", PRN)
    print("=" * 72)

    while True:
        print("\nMENU")
        print("1. Bubble Sort")
        print("2. Quick Sort")
        print("3. Run Both Algorithms")
        print("0. Exit")

        choice = input("Enter choice: ").strip()

        if choice == "0":
            print("Experiment 2 completed.")
            break

        if choice not in ("1", "2", "3"):
            print("Invalid choice. Enter 0, 1, 2 or 3.")
            continue

        original = read_numbers()
        print("\nOriginal array:", original)

        if choice == "1":
            result = bubble_sort(original)
            print("\nFINAL BUBBLE SORT RESULT:", result)

        elif choice == "2":
            result = quick_sort(original[:], 0, len(original) - 1)
            print("\nFINAL QUICK SORT RESULT:", result)

        else:
            bubble_result = bubble_sort(original)
            quick_result = quick_sort(original[:], 0, len(original) - 1)
            print("\nFINAL BUBBLE SORT RESULT:", bubble_result)
            print("FINAL QUICK SORT RESULT:", quick_result)

            if bubble_result == quick_result:
                print("Verification successful: both algorithms agree.")

    print("\nDeveloped by", STUDENT_NAME)


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nProgram stopped safely.")
    except Exception as error:
        print("\nUnexpected error:", type(error).__name__, "-", error)
    finally:
        try:
            input("\nPress ENTER to close...")
        except EOFError:
            pass
