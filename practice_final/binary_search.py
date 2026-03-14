
def binary_search(arr, low, high, key):
    if low <= high:
        mid = (low + high) // 2

        if arr[mid] == key:
            return mid
        
        elif key > arr[mid]:
            return binary_search(arr, mid+1, high, key)
        else:
            return binary_search(arr, low, mid-1, key)
    
    return -1

    

arr = [1,2,3,4,5]
key = 4
print(binary_search(arr, 0, len(arr)-1, key))