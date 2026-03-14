
def find_sub_strings(st):
    lst = list()
    sub_st = ""
    for i in range(len(st)):
        for j in range(i, len(st)):
            sub_st = ""
            for k in range(i, j+1):
                sub_st = sub_st + st[k]
            lst.append(sub_st)

    return lst




def find_count(st):
    d = dict()
    for i in st:
        if i in d:
            d[i] = d[i] + 1
        else:
            d[i] = 1

    maximum = float('-inf')
    minimum = float('inf')

    for key, value in d.items():
        if value > maximum:
            maximum = value

    for key, value in d.items():
        if value < minimum:
            minimum = value

    return maximum, minimum


def beautiful(st):
    lst = list()
    sub_lst = find_sub_strings(st)
    for i in sub_lst:
        maximim, minimum = find_count(i)
        lst.append(maximim-minimum)
    
    print(sub_lst)
    print(lst)
    return sum(lst)


print(beautiful("aayyyuusshhhh"))

