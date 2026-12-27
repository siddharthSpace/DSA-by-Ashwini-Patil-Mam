def linear_search(arr , target):
    for i in range (len(arr)):
        if arr[i
        ] == target:
            return i
        return - 1
num = [12,23,42,23,4,42,24]
index = linear_search(num,52)
print(index)