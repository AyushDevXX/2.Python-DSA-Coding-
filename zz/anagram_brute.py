
def is_equal(str1, str2):
    if sorted(str1) == sorted(str2):
        return True

def find_anagram_indexes(str1, str2):
    result = list()
    k = len(str2)

    for i in range(len(str1)-k+1):
        window = str1[i: i+k]
        if is_equal(window, str1):
            result.append(i)

    return result