

# def print_permutations(st, perm):
#     if len(st) == 0:
#         print(perm)

#     for i in range(len(st)):
#         current = st[i]
#         new_st = st[: i] + st[i+1 :]
#         print_permutations(new_st, perm+current)


# print_permutations("ABC", "")




# def bubble_sort(arr):
#     for i in range(len(arr)):
#         for j in range(len(arr) -i -1):
#             if arr[j] > arr[j+1]:
#                 arr[j], arr[j+1] = arr[j+1], arr[j]

#     return arr

# arr = [3,4,2,1,5]
# print(bubble_sort(arr=arr))


# def insertion_sort(arr):
#     for i in range(1, len(arr)):
#         key = arr[i]
#         j = i -1
#         while j >= 0 and arr[j] >= key:
#             arr[j+1] = arr[j]
#             j = j -1
#         arr[j+1] = key

#     return arr

# arr = [3,4,2,1,5, 23, 11, 34]
# print(insertion_sort(arr))

# def check_palinderome(num):
#     oldnum = num

#     newnum = 0
#     while num > 0:
#         temp = num % 10
#         newnum = newnum*10 + temp
#         num = num // 10

#     if oldnum == newnum:
#         return True
#     return False

# print(check_palinderome(7887))

# def arm_strong(num):
#     num_st = str(num)
#     n = len(num_st)
#     new_num = sum([int(i) ** n for i in num_st])

#     if num == new_num:
#         return True
#     return False


# arr = [1,2,3,4,5]

# lst = list(map(lambda x: x*x, arr))
# print(lst)

# filtered = list(filter(lambda x: x%2==0, arr))
# print(filtered)

# from functools import reduce

# reduced = reduce(lambda x, y: x+y, arr, 0)
# print(reduced)


def greet(func):
    def wrapper(*args, **kwargs):
        print("upar print.....")
        func( *args, **kwargs)
        print("print neeche.....")
    return wrapper


@greet
def func(lst):
    for i in range(len(lst)):
        print(lst[i], end=" ")
    print()

lst = [1,2,3,4,5,6,7]
func(lst)