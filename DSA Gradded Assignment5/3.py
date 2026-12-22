def Bubble_Sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]


def Binary_Search(arr, target):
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


n = int(input("Enter number of elements: "))
arr = []
for i in range(n):
    val = int(input(f"Enter element {i + 1}: "))
    arr.append(val)

Bubble_Sort(arr)
print("Sorted array:", arr)

target = int(input("Enter element to search: "))
pos = Binary_Search(arr, target)

if pos != -1:
    print(f"Element found at index {pos}")
else:
    print("Element not found")