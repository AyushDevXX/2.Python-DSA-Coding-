

# def alternate_string_merge(str1, str2):
#     new_st = ""
#     i = 0
#     j = 0

#     flag = True

#     while i < len(str1) and j < len(str2):
#         if flag == True:
#             new_st = new_st + str1[i]
#             i = i + 1
#         else:
#             new_st = new_st + str2[j]
#             j = j + 1  
#         flag = not flag
            
#     while i < len(str1):
#         new_st = new_st + str1[i]
#         i = i + 1

#     while j < len(str2):
#         new_st = new_st + str2[j]
#         j = j + 1
 
#     return new_st


# print(alternate_string_merge("abc", "pqr"))



def find_last_occurence(string, idx, key):
    if idx == len(string):
        return -1
    
    if string[idx] == key:
        next_idx = find_last_occurence(string, idx+1, key)
        if next_idx != -1:
            return next_idx
        else:
            return idx
        
    return find_last_occurence(string, idx+1, key)


def find_last(arr, key):
    new_lst = []
    for i in range(len(arr)):
        new_lst.append(find_last_occurence(arr[i], 0, key))

    return new_lst

arr = ["satish", "manisha", "pawana", "ankita", "gagan"] 
key = "a"

print(find_last(arr, key))




    
    
