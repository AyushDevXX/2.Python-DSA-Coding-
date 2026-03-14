

# def two_sum_brute(arr, target):
#     result = []
#     for i in range(len(arr)):
#         for j in range(i+1, len(arr)):
#             if arr[i] + arr[j] == target:
#                 result.append(i)
#                 result.append(j)
    
#     return result

# arr = [2, 7, 11, 15]
# target = 9
# print(two_sum_brute(arr, target))


def two_sum_optimized(arr, target):

    dict_map =  {}

    for i in range(len(arr)):
        current = arr[i]
        complement = target - current

        if complement in dict_map:
            return [i, dict_map[complement]]
        
        dict_map[current] = i

    
arr = [2, 7, 11, 15]
target = 9
print(two_sum_optimized(arr, target))