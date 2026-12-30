# def bubble(arr):
#     n = len(arr)
#     for i in range(n):
#         swapped = False
#         for j in range(0, n - i - 1):
#             if arr[j] > arr[j+1]:
#                 arr[j],arr[j+1] = arr[j+1],arr[j]
#                 swapped = True
#                 if not swapped:
#                     break
#     return arr

# print(bubble([5,2,1,3,6,9]))





def bubble(arr):
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range (0 , n - i - 1):
            if arr[j] > arr[j+1]:
                arr[j],arr[j+1] = arr[j+1],arr[j]
                swapped = True
        if not swapped:
            break
    return arr

print(bubble([5,2,6,7,4,3,1]))