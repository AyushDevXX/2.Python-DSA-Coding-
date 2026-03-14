# rotate array by k optimized

# array reversing function 
def reverse_array(arr,start, end):
    while start < end:
        arr[start], arr[end] = arr[end], arr[start]
        start = start + 1
        end = end - 1
    return arr



def rotate_by_k_optimized(arr, k):
    k = k % len(arr)
    reversed_arr = reverse_array(arr, 0, len(arr) - 1)
    reversed_two = reverse_array(reversed_arr, 0, len(arr)-k-1)
    reversed_three = reverse_array(reversed_two, len(arr)-k, len(arr)-1)

    return reversed_three




arr = [1,2,3,4,5,6]

print(rotate_by_k_optimized(arr, 7))