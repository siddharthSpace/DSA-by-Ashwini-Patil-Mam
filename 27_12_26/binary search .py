def binary(arr , target):
    left  = 0
    right = len(arr) - 1

    while left <= right:
        mid = len(arr)//2

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid + 1
    return - 1
num=[1,3,5,2,8,6,9]
target = 8
index= binary(num , target)
print("index:", index)