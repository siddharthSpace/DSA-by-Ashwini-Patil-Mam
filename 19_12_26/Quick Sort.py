def quick_sort(arr):
    # Base case: a list of 0 or 1 item is already sorted
    if len(arr) <= 1:
        return arr

    # Pick the middle item as the pivot
    pivot = arr[len(arr) // 2]

    left = [x for x in arr if x < pivot]      # Smaller than pivot
    middle = [x for x in arr if x == pivot]   # Equal to pivot
    right = [x for x in arr if x > pivot]     # Bigger than pivot

    # Sort left and right piles, then combine them
    return quick_sort(left) + middle + quick_sort(right)

print(quick_sort([5, 2, 8, 1, 3]))  # [1, 2, 3, 5, 8]