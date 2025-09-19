def bubble_sort(arr):
    n = len(arr) 
    for i in range(0, n - 1):
        for j in range(0, n - 1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr
                

def binary_search(lst, val):
    start = 0
    end = len(lst) - 1
    while start <= end:
        mid = (start + end) // 2
        if lst[mid] == val:
            return mid
        elif lst[mid] > val:
            end = mid - 1
        else:
            start = mid + 1
    return -1


lst = [1, 2, 4, 7, 11, 22, 38, 42, 43]
arr = [1, 2, 56, 32, 51, 2, 8, 92, 15]
print("Binary Search result = ", binary_search(lst, val = 43))
print("Bubble Sort list = ", bubble_sort(arr))