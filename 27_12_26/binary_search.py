def binary_search(arr, target):
    low = 0
    high = len(arr)-1

    while low < = high:
        mid = low+(high-low) // 2

        if arr[mid] == target:
            return mid
        elif arr[mid]<target:
            low=mid+1
        else:
            high=mid+1
    return -1

num =[2,5,8,9,16,20,25,45,78]
index = binary_search(num,20)
print(index)