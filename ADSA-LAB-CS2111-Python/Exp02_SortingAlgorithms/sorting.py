def bubble_sort(arr):
    n = len(arr)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

def partition(arr, low, high):
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1

def quick_sort(arr, low, high):
    if low < high:
        pi = partition(arr, low, high)
        quick_sort(arr, low, pi - 1)
        quick_sort(arr, pi + 1, high)
    return arr

if __name__ == "__main__":
    data = [34, 12, 7, 89, 45, 23]
    print(f"Original Array: {data}")
    choice = int(input("Choose Sorting:\n1. Bubble Sort\n2. Quick Sort\nChoice: "))
    if choice == 1:
        print("Sorted:", bubble_sort(data.copy()))
    elif choice == 2:
        print("Sorted:", quick_sort(data.copy(), 0, len(data) - 1))
    else:
        print("Invalid choice")
