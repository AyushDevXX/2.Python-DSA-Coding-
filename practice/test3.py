
def conquer(arr, low, mid, high):
    merged = list()

    idx1 = low
    idx2 = mid + 1

    while idx1 <= mid and idx2 <= high:
        if arr[idx1] < arr[idx2]:
            merged.append(arr[idx1])
            idx1 = idx1 + 1
        else:
            merged.append(arr[idx2])
            idx2 = idx2 + 1

    while idx1 <= mid:
        merged.append(arr[idx1])
        idx1 = idx1 + 1

    while idx2 <= high:
        merged.append(arr[idx2])
        idx2 = idx2 + 1

    for i in range(len(merged)):
        arr[low + i] = merged[i]




def divide(arr, low, high):
    if low < high:
        mid = int((low + high)/2)
        divide(arr, low, mid)
        divide(arr, mid+1, high)
        conquer(arr, low, mid, high)


arr = [3,4,2,1,5, 23, 11, 34]
divide(arr, low=0, high=len(arr)-1)
print(arr)
