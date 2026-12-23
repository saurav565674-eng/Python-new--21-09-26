partition_count = 0
swap_count = 0

def partition(low, high, arr):
    global swap_count, partition_count
    partition_count += 1

    pivot = arr[low]
    i = low - 1
    j = high + 1

    while True:
      
        i += 1
        while arr[i] < pivot:
            i += 1


        j -= 1
        while arr[j] > pivot:
            j -= 1


        if i >= j:
            return j

  
        arr[i], arr[j] = arr[j], arr[i]
        swap_count += 1


def quicksort(low, high, arr):
    if low < high:
        p = partition(low, high, arr)
        quicksort(low, p, arr)
        quicksort(p + 1, high, arr)



arr = [10, 7, 8, 9, 1, 5]
quicksort(0, len(arr) - 1, arr)

print("Sorted array:", arr)
print("Partition count:", partition_count)
print("Swap count:", swap_count)