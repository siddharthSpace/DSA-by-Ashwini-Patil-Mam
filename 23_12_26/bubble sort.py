# def bubble(arr):
#     n = len(arr)
#     for i in range(n):
#         swapped = False
#         for j in range(0 , n - i - 1):
#             if arr[j] > arr[j+1]:
#                 arr[j],arr[j+1] = arr[j+1], arr[j]
#                 swapped = True
#             if not swapped:
#                 break
#         return arr

# nums = [12,45,26,4,5,3,6,8,9,99]
# print(bubble(nums))




def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr

nums = [28, 17, 44, 5, 10, 81, 11]
print("Bubble Sort:", bubble_sort(nums.copy()))