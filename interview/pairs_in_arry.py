def print_pairs(arr: list):
    for i in range(len(arr)):
        for j in range(i+1, len(arr)):
            print(f"({arr[i]},{arr[j]})", end=" ")
        print()


arr = [1,2,3,4,5,6]

print_pairs(arr)