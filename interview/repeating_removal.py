
def remove_duplicate(st, idx, newst, map_arr):
    if idx == len(st):
        print(st)
        return
    
    if map_arr[ord(st[idx]) - ord("a")] == True:
        remove_duplicate(st, idx+1, newst, map_arr)
    else:
        map_arr[ord(st[idx]) - ord("a")] = True
        remove_duplicate(st, idx+1, newst + st[idx], map_arr)

map_arr = [False] * 25

