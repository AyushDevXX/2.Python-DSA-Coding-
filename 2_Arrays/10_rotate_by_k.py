# rotating the array by k times - first way.
def rotate_array(arr, k):
    for i in range(k):
        current_first = arr[0]
        for j in range(1, len(arr)):
            arr[j - 1] = arr[j]
        arr[len(arr)-1] = current_first
        print(arr)



arr = [1,2,3,4,5]

rotate_array(arr,3)

# rotating the array by k times - second way
def rotate_array(arr, k):
    for i in range(k):
        current_first = arr[0]
        for j in range(len(arr)-1):
            arr[j] = arr[j + 1]
        arr[len(arr)-1] = current_first
        print(arr)



arr = [1,2,3,4,5]

rotate_array(arr,3)