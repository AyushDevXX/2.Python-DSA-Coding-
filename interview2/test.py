
def find_repeating(st):
    d = {}

    for i in st:
        if i in d:
            d[i] = d[i] + 1
        else:
            d[i] = 1

    return d

st = "ayuuush55###@@@7ghjja"
print(find_repeating(st))



def print_short(st):
    lst = st.split(" ")
    for i in range(len(lst)):
        if i == len(lst) - 1:
            print(lst[i].capitalize(), end= " ")
        else:
            print(f"{lst[i][0].capitalize()}. ", end="")

name = "netaji subhash chandra bose"
# output
# N. S. C. Bose
print_short(name)