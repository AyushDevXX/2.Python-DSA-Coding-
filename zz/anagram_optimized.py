

# def find_anagrams(str1, str2):

#     indexes = []

#     if len(str2) > len(str1):
#         return indexes
    
#     freq = {}

#     for i in str2:
#         if i in freq:
#             freq[i] = freq[i] + 1
#         else:
#             freq[i] = 1

#     count = len(str2)
#     left = 0
#     right = 0

#     while right < len(str1):
#         if str1[right] in freq:
#             if freq[str1[right]] > 0:
#                 count = count - 1
#             freq[str1[right]] = freq[str1[right]] - 1

#         right = right + 1

#         if count == 0:
#             indexes.append(left)

#         if right - left == len(str2):
#             if str1[left] in freq:
#                 if freq[str1[left]] >= 0:
#                     count = count + 1
#                 freq[str1[left]] = freq[str1[left]] + 1
#             left = left + 1

#     return indexes
            

def find_anagrams(str1, str2):

    result = []

    if len(str2) > len(str1):
        return result
    
    freq = {}

    for i in str2:
        if i in freq:
            freq[i] = freq[i] + 1
        else:
            freq[i] = 1


    left = 0
    right = 0
    count = len(str2)

    while right < len(str1):
        if str1[right] in freq:
            if freq[str1[count]] >= 0:
                count = count - 1
            freq[str1[right]] -= 1

        right = right + 1

        if count == 0:
            result.append(left)

        if right - left == len(str2):
            if str1[left] in freq:
                if freq[str1[left]] >= 0:
                    count = count + 1
                freq[str1[left]] += 1

            left = left + 1

        return result