# def bubble_sort(arr):
#     n = len(arr)
#     for i in range(n):
#         swapped = False
#         for j in range(0, n - i - 1):
#             if arr[j] > arr[j+1]:
#                 arr[j],arr[j+1] = arr[j+1],arr[j]
#                 swapped = True
#         if not swapped:
#             break
#     return arr
# print(bubble_sort([5,4,2,8,3,9]))





# def bubble_sort(arr):
#     n = len(arr)
#     for i in range(n):
#         swapped = False
#         for j in range(0, n - i - 1):
#             if arr[j] > arr[j + 1]:
#                 arr[j],arr[j+1] = arr[j+1], arr[j]
#                 swapped = True
#                 if not swapped:
#                     break
#     return arr
# print(bubble_sort([8,2,7,6,4]))





# def bubble_sort(arr):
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
# print(bubble_sort([5,4,7,2,3,6]))













# Merge Sort

# def merge_sort(arr):
#     if len(arr) <= 1:
#         return arr

#         mid = len(arr) // 2
#         left = merge.sort(arr[:mid])
#         right = merge.sort(arr[mid:])
#         return merge(left,right)

# def merge(left,right):
#      result = []
#      i = j = 0
     
#      while i < len(left) and j < len(right):
#         if left[i] <= right[j]:
#             result.append(left[j])
#             i + = 1
#         else:
#             result.append(right[j])
#             j += 1
#             result.extend(left[i:])
#             result.extend(right[j:])
#             return result

# print(merge_sort([5,4,8,6,7,9,1,3]))



# def merge_sort(arr):
#     if len(arr) <= 1:
#         return arr

#     mid = len(arr) // 2
#     left = merge_sort(arr[:mid])
#     right = merge_sort(arr[mid:])

#     return merge(left, right)

# def merge(left, right):
#     result = []
#     i = j = 0

#     while i < len(left) and j < len(right):
#         if left[i] <= right[j]:
#             result.append(left[i])
#             i += 1
#         else:
#             result.append(right[j])
#             j += 1

#     result.extend(left[i:])
#     result.extend(right[j:])
#     return result

# print(merge_sort([5, 3, 8, 4, 2]))



















def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

def merge(left , right):
    result = []
    i = j = o

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result

print(merge_sort([2,4,6,3,1,7,5,9]))