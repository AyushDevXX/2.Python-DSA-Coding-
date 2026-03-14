
def insertion_sort(arr):
    n = len(arr)
    for i in range(1, n):
        key = arr[i]
        j = i -1
        while arr[j] >= key and j >= 0:
            arr[j+1] = arr[j]
            j = j - 1
        arr[j+1] = key

    return arr

arr = [2,1,5,4,7,3]
print(insertion_sort(arr))