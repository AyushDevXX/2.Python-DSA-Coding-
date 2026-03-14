
def find_prefix_max(arr):
    prefix_arr = [0] * len(arr)
    prefix_arr[0] = arr[0]
    for i in range(1, len(arr)):
        prefix_arr[i] = max(prefix_arr[i-1], arr[i])
    return prefix_arr


def find_suffix_max(arr):
    n = len(arr)
    suffix_max = [0] * len(arr)
    suffix_max[n-1] = arr[n-1]
    for i in range(n-2, -1, -1):
        suffix_max[i] = max(suffix_max[i+1], arr[i])
    return suffix_max


def trapping_rain_water(arr):
    prefix_arr = find_prefix_max(arr)
    suffix_arr = find_suffix_max(arr)

    total = 0
    for i in range(len(arr)):
        total = total + (min(prefix_arr[i], suffix_arr[i]) - arr[i])
    return total

arr = [0, 1, 0, 2, 1, 0, 1, 3, 1, 2, 1]

print(trapping_rain_water(arr))