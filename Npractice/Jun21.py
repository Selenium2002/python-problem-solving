# Find the majority element in an array i.e. the element whose occurance exceeds n/2 where n is the length of the array.

def get_majority_element(nums):
    majority_element = -1
    n = len(nums)
    for i in range(n):
        cntr = 0
        for j in range(n):
            if nums[j] == nums[i]:
                cntr+=1
        if cntr > n/2:
            majority_element = nums[i]
    print(majority_element)


nums = [2,3,2,3,1,3,3,1,2,3,3,3,2]
get_majority_element(nums)