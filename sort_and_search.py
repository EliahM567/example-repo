list1 = [27, -3, 4, 5, 35, 2, 1, -40, 7, 18, 9, -1, 16, 100]

def sequential_search(target, items):
    for index in range(len(items)):
        if items[index] == target:
            return index
        
    return None

target_item = 9
result = sequential_search(target_item, list1)

if result is not None:
    print(f"Item {target_item} found at index {result}.")
else:
    print(f"Item {target_item} not found in the list.")

# This algorithm was a good choice because the list is not in order.

# Insertion sort
def insertion_sort(arr):
    # Traverse through 1 to len(arr)
    for i in range(1, len(arr)):
        key = arr[i] # Element to be inserted 
        j = i - 1

        # Move elements of arr[0.. i-1], that are greater than key
        # to one position ahead of their current position
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key
    return arr

sorted_list = insertion_sort(list1)
print(f"Sorted list: {sorted_list}")

# Binary Search
def binary_search(target, items): 
    low, high = 0, len(items) - 1 
 
    # Keep iterating until the low and high cross 
    while high >= low: 
        # Find midpoint 
        mid = (low + high) // 2 
 
        # If item is found at midpoint, return its index 
        if items[mid] == target: 
            return mid 
        # Else, if item at midpoint is less than target, 
        # search the second half of the list 
        elif items[mid] < target: 
            low = mid + 1 
        # Else, search the first half 
        else: 
            high = mid - 1 
 
    # Returns None if item not found 
    return None 
 
# Set target item
target_item = 9
result = binary_search(target_item, sorted_list) 

if result is not None: 
    print(f"Item {target_item} found at index {result}.") 
else: 
    print(f"Item {target_item} not found in the list.") 

# You would use binary search in the real world on a sorted
# list, because every step cuts the list in half
# saving you a lot of time.