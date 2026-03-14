
def find_prev_high(arr: list):
    prev_high = [-1] * len(arr)
    stack = []


    for i in range(len(arr)):
        current = arr[i]
        while stack and current >= stack[-1]:
            stack.pop()

        if len(stack) != 0:
            prev_high[i] = stack[-1]

        stack.append(current)

    return prev_high

arr = [4, 5, 2, 10, 8]
print(find_prev_high(arr))