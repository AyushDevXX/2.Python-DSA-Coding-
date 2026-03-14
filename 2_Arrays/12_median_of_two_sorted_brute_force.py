# median of two sorted arrays (Brute force approach)

def find_median(arr1: list, arr2: list):

    temp_arr = []

    # two pointer approach to merge the sorted arrays
    idx1 = 0
    idx2 = 0
    while(idx1 <= (len(arr1)-1) and idx2 <= (len(arr2)-1)):
        if(arr1[idx1] <= arr2[idx2]):
            temp_arr.append(arr1[idx1])
            idx1 += 1
        else:
            temp_arr.append(arr2[idx2])
            idx2 +=1

    while idx1 <= (len(arr1)-1): 
        temp_arr.append(arr1[idx1])
        idx1 += 1


    while idx2 <= (len(arr2)-1): 
        temp_arr.append(arr2[idx2])
        idx2 += 1
    
    print(f"the merged array is: {temp_arr}")
    # finding the median
    low = 0
    high = len(temp_arr)-1
    mid = low+high//2

    if(len(temp_arr)%2 == 0):
        median = (temp_arr[mid] + temp_arr[mid+1]) / 2
        return median
    
    median = temp_arr[mid]

    return median


arr1 = [2, 3, ]
arr2 = [1, 4, 7, 9]

print(find_median(arr1, arr2))



