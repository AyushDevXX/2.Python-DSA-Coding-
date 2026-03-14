
# def greet(func):
#     def wrapper(*args, **kwargs):
#         print("upper statement.....")
#         func(*args, **kwargs)
#         print("lower statement.....")
#     return wrapper


# @greet
# def sum(a, b):
#     print(a+b)

# sum(5,6)




# emp_id
# emp_name


# dept_id
# salary

# select count(*) from employees
# inner join employee.emp_id = departments.dept_id




def groupAnagrams(strs):
    anagram_map = {}   # normal dictionary

    for s in strs:
        key = ''.join(sorted(s))

        # agar key pehle se nahi hai
        if key not in anagram_map:
            anagram_map[key] = []

        # string add karo
        anagram_map[key].append(s)

    return list(anagram_map.values())

words = ["eat", "tea", "tan", "ate", "nat", "bat"]
result = groupAnagrams(words)
print(result)

# def two_sum(arr, target):
#     num_dict = dict()

#     for i in range(len(arr)):
#         num = arr[i]

#         complement = target - num
#         if complement in num_dict:
#             return [i, num_dict[complement]]
#         num_dict[num] = i

# arr = [2, 7, 11, 15]
# target = 9
# print(two_sum(arr, target))