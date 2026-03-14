
def selection_sort(arr):
    for i in range(len(arr)):
        small = arr[i]
        pos = i
        for j in range(i+1, len(arr)):
            if arr[j] < small:
                pos = j
        arr[i], arr[pos] = arr[pos], arr[i]

        print(arr)

arr = [2,1,5,4,7,3]
selection_sort(arr)