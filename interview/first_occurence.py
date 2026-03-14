
# def first_occurence(arr, idx, key):
#     if idx == len(arr):
#         return -1 
    
#     if arr[idx] == key:
#         return idx
    
#     return first_occurence(arr, idx+1, key)

# arr = [2,1,5,4,7,3]
# idx = 0
# print(first_occurence(arr, idx, 7))


# def last_occurence(arr, idx, key):
#     if idx == len(arr):
#         return -1
    
#     if arr[idx] == key:
#         next_occ = last_occurence(arr, idx+1, key)
#         if next_occ != -1:
#             return next_occ
#         return idx
    
#     return last_occurence(arr, idx+1, key)

# arr2 = [2, 1, 5, 4, 7, 3, 1, 4, 6, 1, 6, 7]
# print(last_occurence(arr2, 0, 1))


# def count_vowel(st: str):
#     s = {"a", "e", "i", "o", "u", "A", "E", "I", "O", "U"}

#     count = 0
#     for i in st:
#         if i in s:
#             count = count + 1

#     return count


# print(count_vowel("ayushayush"))


# def print_permutations(st, idx, newst):
#     if len(st)==0:
#         print(newst)
#         return

#     for i in range(len(st)):
#         current = st[i]
#         next_st = st[:i] + st[i+1:]
#         print_permutations(next_st, i+1, newst+current)

# print_permutations("ABC", 0, "")