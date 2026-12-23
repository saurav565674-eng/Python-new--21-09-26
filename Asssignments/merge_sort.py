partition_count = 0
comparison_count = 0 

def mergeSort(nums): 
    global partition_count 
    if len(nums)<=1: 
        return nums 
    mid = len(nums)//2 
    left = mergeSort(nums[:mid]) 
    right = mergeSort(nums[mid:]) 
    partition_count+=1 
    return merge(left,right) 

def merge(left,right): 
    temp = [] 
    i = j = 0 
    global  comparison_count 
    while i < len(left) and j < len(right): 
        comparison_count+=1 
        if left[i] <= right[j]: 
            temp.append(left[i]) 
            i+=1 
        else: 
            temp.append(right[j]) 
            j+=1 
    temp.extend(left[i:]) 
    temp.extend(right[j:]) 
    return temp 
arr = [28, 17, 44, 5, 10, 81, 11] 
print("Original array:",arr) 
arr = mergeSort(arr) 
print("Sorted array:",arr) 
print(f"Partition count: {partition_count}") 
print(f"Comparison count: {comparison_count}") 