# def binary(arr, target):
#     left = 0
#     right = len(arr) - 1

#     while left <= right:
#         mid = (left + right) // 2
#     if arr[mid] == target:
#         return mid
#     elif arr[mid] < target:
#         left = mid + 1
#     else:
#         right = mid - 1
    
#     return - 1

# print()

# num = [4,8,15,16,23]
# target = 23







def binary(arr , target):
    left = 0
    right = len(arr) - 1

    while left <= right:
        mid = (left + right) // 2
    if arr[mid] == target:
        return mid
    elif arr [mid] < target:
        left = mid + 1
    else:
        right = mid + 1
    
    return - 1

