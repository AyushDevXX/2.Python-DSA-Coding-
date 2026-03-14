
def group_anagrams(lst):

    dict_map = {}

    for i in lst:
        key = "".join(sorted(i))

        if key not in dict_map:
            dict_map[key] = []

        dict_map[key].append(i)

    return list(dict_map.values())


words = ["eat", "tea", "tan", "ate", "nat", "bat"]
print(group_anagrams(words))