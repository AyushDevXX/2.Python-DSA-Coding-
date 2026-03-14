def check_armstrong(num):
    num_str = str(num)
    n = len(num_str)
    new = sum([int(i)**n for i in num_str])

    if num == new:
        return True
    return False


print(check_armstrong(153))