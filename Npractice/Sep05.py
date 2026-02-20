# Find the number of subarrays that sum up to a given value k. 
# Given  arr[] = [10, 2, -2, -20, 10] and the target sum, k, where k = -10.
# The the following subarrays sum uo to -10:
# [10, 2, -2, -20]
# [2, -2, -20, 10]
# [-20, 10]
# So the program should return 3 as we have 3 subarray whose elements sum up to -10.

def count_subarrays(arr, k):
    counter = 0;
    arr_len = len(arr);
    for i in range(arr_len):
        local_sum = 0
        for j in range(i, arr_len):
            local_sum+=arr[j]
            if local_sum == k:
                counter+=1
                break
    print(counter)

arr = [10, 2, -2, -20, 10]
k = -10
count_subarrays(arr,k)







    

