
# def binary_search_loop(arr, key):
#     low = 0
#     high = len(arr) - 1

#     while(low <= high):
#         mid = (low+high) // 2

#         if key == arr[mid]:
#             return mid

#         elif key < arr[mid]:
#             high = mid + 1

#         elif key > arr[mid]:
#             low = mid + 1

#     return -1


def binary_search_recursion(arr, low, high, key):
    if low <= high:

        mid = (low + high) // 2

        if arr[mid] == key:
            return mid
        
        elif key < arr[mid]:
            return binary_search_recursion(arr, low, mid-1, key)
        
        elif  key > arr[mid]:
            return binary_search_recursion(arr, mid+1, high, key)
        
    return -1

arr = [1,2,3,5,7,9]

print(binary_search_recursion(arr, 0, len(arr) - 1, 3))
            