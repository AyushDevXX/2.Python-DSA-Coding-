
def conquer(arr, low, mid, high):
    merged = list()

    idx1 = low
    idx2 = mid + 1

    while(idx1 <= mid and idx2 <= high):
        if arr[idx1] <= arr[idx2]:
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


def merge_divide(arr, low, high):
    if low < high:
        mid = (low + high) // 2
        merge_divide(arr, low, mid)
        merge_divide(arr, mid+1, high)
        conquer(arr, low, mid, high)


arr = [2,1,5,4,7,3]
merge_divide(arr, 0, len(arr) - 1)

print(arr)