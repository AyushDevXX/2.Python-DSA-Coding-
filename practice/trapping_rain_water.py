
def find_pref_max_arr(arr):
    pref_max_arr = [0] * len(arr)
    pref_max_arr[0] = arr[0]
    for i in range(1, len(arr)):
        pref_max_arr[i] = max(arr[i], pref_max_arr[i-1])
    return pref_max_arr

def find_suff_max_arr(arr):
    suff_max_arr = [0] * len(arr)
    suff_max_arr[len(suff_max_arr)-1] = arr[len(arr) -1]
    for i in range(len(arr)-1-1, -1, -1):
        suff_max_arr[i] = max(arr[i], suff_max_arr[i+1])
    return suff_max_arr


def trapping_rain_water(arr):
    prefix_arr = find_pref_max_arr(arr)
    suffix_arr = find_suff_max_arr(arr)

    total = 0
    for i in range(len(arr)):
        current_water = min(prefix_arr[i], suffix_arr[i]) - arr[i]
        total = total + current_water
    
    return total