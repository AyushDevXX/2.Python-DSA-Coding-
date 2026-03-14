
def print_subarrays(arr):
    for i in range(len(arr)):
        for j in range(i, len(arr)):
            for k in range(i,j):
                print(arr[k], end=" ")
            print()

# arr = [1,2,3,4,5,6]
# print_subarrays(arr)

def max_sum_subarray(arr):
    max_sum = 0
    curr_sum = 0
    for i in range(len(arr)):
        for j in range(i, len(arr)):
            curr_sum = 0
            for k in range(i,j):
                curr_sum = curr_sum + arr[k]
                print(f"curr_sum: {curr_sum}    max_xum: {max_sum}")
            if curr_sum > max_sum:
                max_sum = curr_sum
    
    return max_sum

arr = [1,2,3,4,5,6]
max_sum_subarray(arr)