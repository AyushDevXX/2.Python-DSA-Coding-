def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(n-i-1):
            if arr[j] >= arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

    return arr


def find_missing_number(arr:list):
    sorted_arr = bubble_sort(arr)
    print(sorted_arr)
    missing = None
    for i in range(0, len(sorted_arr) - 1):
        diff = arr[i + 1] - arr[i]
        if diff > 1:
            missing = arr[i + 1] = arr[i] + 1
            return missing
        

arr = [1,2, 4, 3, 5,7]

print(find_missing_number(arr))