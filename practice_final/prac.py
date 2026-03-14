# def conquer(arr, low, mid, high):
#     merged = []

#     idx1 = low
#     idx2 = mid + 1

#     while idx1 <= mid and idx2 <= high:
#         if arr[idx1] < arr[idx2]:
#             merged.append(arr[idx1])
#             idx1 += 1
#         else:
#             merged.append(arr[idx2])
#             idx2 += 1

#     while idx1 <= mid:  
#         merged.append(arr[idx1])
#         idx1 += 1

#     while idx2 <= high:
#         merged.append(arr[idx2])
#         idx2 += 1

#     for i in range(len(merged)):
#         arr[low + i] = merged[i]


# def divide(arr, low, high):
#     if low < high:
#         mid = (low + high) // 2
#         divide(arr, low, mid)
#         divide(arr, mid + 1, high)
#         conquer(arr, low, mid, high)


# arr = [1, 5, 4, 3, 6]
# divide(arr, 0, len(arr) - 1)
# print(arr)


# def alternate_merge(str1, str2):
#     new_str = ""

#     idx1 = 0
#     idx2 = 0

#     flag = True

#     while idx1 < len(str1) and idx2 < len(str2):
#         if flag == True:
#             new_str = new_str + str1[idx1]
#             idx1 = idx1 + 1
#         else:
#             new_str = new_str + str2[idx2]
#             idx2 = idx2 + 1
#         flag = not flag

#     while idx1 < len(str1):
#         new_str = new_str + str1[idx1]
#         idx1 = idx1 + 1

#     while idx2 < len(str2):
#         new_str = new_str + str2[idx2]
#         idx2 = idx2 + 1

#     return new_str


# print(alternate_merge("abc", "pqr"))


# def bubble_sort(arr):
#     n = len(arr)
#     for i in range(len(arr)):
#         for j in range(len(arr) - i -1):
#             if arr[j] > arr[j+1]:
#                 arr[j], arr[j+1] = arr[j+1], arr[j]

#     return arr

# arr = [3,4,2,5,1]
# print(bubble_sort(arr=arr))

# def insertion_sort(arr):
#     for i in range(len(arr)):
#         key = arr[i]
#         j = i - 1
#         while j>=0 and arr[j] >= key:
#             arr[j+1] = arr[j]
#             j = j - 1
#         arr[j+1] = key

#     return arr

# arr = [3,4,2,5,1]
# print(insertion_sort(arr))


# def two_sum(arr, target):

#     map_dict = dict()
#     for i in range(len(arr)):
#         num = arr[i]
#         complement = target - num
#         if complement in map_dict:
#             return [i, map_dict[complement]]
        
#         map_dict[num] = i

# arr = [2, 7, 11, 15]
# target = 9
# print(two_sum(arr, target))


# def group_anagrams(lst):

#     map_dict = dict()

#     for i in lst:
#         key = "".join(sorted(i))

#         if key not in map_dict:
#             map_dict[key] = []

#         map_dict[key].append(i)

#     return list(map_dict.values())

# words = ["eat", "tea", "tan", "ate", "nat", "bat"]
# print(group_anagrams(words))


# def helper(matrix, row, col, path, ans, visited):
#     rows = len(matrix)
#     cols = len(matrix[0])
#     # base cases
#     if row < 0 or col < 0 or row >= rows or col >= cols or matrix[row][col]==0 or visited[row][col] == True:
#         return
    
#     if row == rows-1 and col == cols-1:
#         ans.append(path)
#         return
    
#     visited[row][col] = True

#     helper(matrix, row, col+1, path+"R", ans, visited)
#     helper(matrix, row, col-1, path+"L", ans, visited)
#     helper(matrix, row-1, col, path+"U", ans, visited)
#     helper(matrix, row+1, col, path+"D", ans, visited)

#     visited[row][col] = False


# def maze_problem(matrix):

#     path = ""
#     ans = []
#     visited = [[False for _ in range(len(matrix[0]))] for _ in range(len(matrix))]

#     if matrix[0][0] == 1:
#         helper(matrix, 0, 0, path, ans, visited)
#     return ans, len(ans)

# matrix = [
#     [1, 0, 0, 0],
#     [1, 1, 0, 1],
#     [1, 1, 0, 0],
#     [0, 1, 1, 1]
# ]

# print(maze_problem(matrix))


# def binary_search(arr, low, high, key):
#     if low <= high:
#         mid = (low + high) // 2

#         if arr[mid] == key:
#             return mid
        
#         if key > arr[mid]:
#             return binary_search(arr, mid+1, high, key)
#         else:
#             return binary_search(arr, low, mid - 1, key)
        
#     return -1

# arr = [1,2,3,4,5,6]
# print(binary_search(arr, 0, len(arr)-1, 6))


# def ckeck_brackets(st):
#     stack = []

#     for i in range(len(st)):
#         current = st[i]

#         if current == "(" or current == "[" or current == "{":
#             stack.append(current)
#         else:
#             if len(stack) == 0:
#                 return False
            
#             if stack[-1]=="(" and current == ")" or stack[-1]=="[" and current == "]" or stack[-1]=="{" and current == "}":
#                 stack.pop()
#             else:
#                 return False
        
#     if len(stack) == 0:
#         return True
#     else:
#         return False
    
# print(ckeck_brackets("{()}"))


# def rotate_array(arr, times):
#     for i in range(times):
#         current = arr[0]
#         for j in range(1, len(arr)):
#             arr[j-1] = arr[j]
#         arr[-1] = current

#     return arr

# arr = [1,2,3,4,5]
# print(rotate_array(arr, 2))

# def power(num, n):
#     if n == 0:
#         return 1
    
#     return num * power(num, n-1)

# print(power(2, 3))



