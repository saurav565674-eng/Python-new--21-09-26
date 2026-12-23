def binary_search(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1


def bubble_sort(arr):
    for i in range(len(arr)):
        swapped = False
        for j in range(len(arr) - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break


n = int(input("Enter number of array elements: "))
arr = []

for i in range(n):
    arr.append(int(input(f"Enter element {i+1}: ")))

while True:
    print("\nEnter 1 for Bubble Sort")
    print("Enter 2 for Binary Search")
    print("Enter 3 to Exit")

    ch = input("Enter choice: ")

    match ch:
        case "1":
            bubble_sort(arr)
            print("Sorted array:", arr)

        case "2":
            tar = int(input("Enter element to search: "))
            idx = binary_search(arr, tar)
            if idx != -1:
                print(f"{tar} found at index {idx}")
            else:
                print(f"{tar} not found!")

        case "3":
            break

        case _:
            print("Invalid choice!")