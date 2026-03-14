
def func(lst):
    max = 0
    last_max = 0
    for i in lst:
        if i > max:
            last_max = max
            max = i
    return last_max

lst = [1,2,3,4,5]
print(func(lst))


def check_even_odd(lst):
    new_lst = ["even" if i%2==0 else "odd" for i in lst]
    return new_lst


print(check_even_odd(lst = [1,2,3,4,5]))