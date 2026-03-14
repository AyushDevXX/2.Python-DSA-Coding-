
def find_next_high(arr:list):
    next_high = [-1] * len(arr)
    stack = []

    for i in range(len(arr)-1, -1, -1):
        current = arr[i]
        while len(stack) != 0 and current >= stack[-1]:
            stack.pop()

        if len(stack) != 0:
            next_high[i] = stack[-1]

        stack.append(current)

    return next_high


arr = [4, 5, 2, 10, 8]
print(find_next_high(arr))

