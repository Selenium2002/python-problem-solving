# Find the length of the longest subarray of a target sum.
# Given an array nums = [1,2,3,1,1,1,1,4,2,3] and the target sum is 3, 
# Then one can obtain 3 using these combinations of contigeous elements of the array:
# [1 , 2] --> length = 2
# [3]     --> Length = 1
# [1,1,1] --> Length = 3 --> The function should return 3 as it is the length of the longest
# array that satisfies the target sum.

def get_length_longest_subarray_with_target_sum(nums,target_sum):
    n = len(nums) 
    max_length = 0

    for i in range(n):
        local_sum = 0
        for j in range(i,n):
            local_sum += nums[j]
            if local_sum==target_sum:
                max_length = max(max_length,j-i+1)
                break
            if local_sum>target_sum:
                break
    print(max_length)

def get_length_longest_subarray_two_pointers(nums,targe_sum):
    n = len(nums)
    r =0; l =0 ; sum = 0 ; max_len = 0

    while (r<n):
        while(sum<=targe_sum):
            sum+=nums[r]
            if sum==targe_sum:
                max_len=max(max_len , r-l+1)
            r+=1
            
        while (sum>target_sum):
            sum-=nums[l]
            l+=1
        
            
    print(max_len)
    

nums = [1,2,3,1,1,1,1,4,2,3]
target_sum = 6
#get_length_longest_subarray_with_target_sum(nums,target_sum)
get_length_longest_subarray_two_pointers(nums,target_sum)

