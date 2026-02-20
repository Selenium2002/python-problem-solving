# Find the maximum consecutive ones within a binary array. 

def get_max_consecutive_ones(nums):
    n = len(nums)
    cntr = 0 ; max_consecutive_ones = 0
    for i in range(n):
        if nums[i] ==1:
            cntr+=1
            max_consecutive_ones = max(max_consecutive_ones,cntr)
        else:
            cntr = 0
    print(max_consecutive_ones)

nums  = [1,1,0,1,1,1]
nums1 = [1,0,1,1,0]
#get_max_consecutive_ones(nums1)


# Find the one element that appears once in a given array in which all the elements appear twice except only one element.
# Using the XOR logic function, one can get the number that appears once. For each element exsisting twice in the array, 
# we have nums[i] xor nums[i] = 0 , so every element existing twice in the array will cancel if xored with itself. 
# Lastly, we xor the zeros of all the elements' pairs with the element that appears once that will give the value of this 
# element i.e. nums[i] xor 0 = nums[i]

def get_element_appearing_once(nums):
    n = len(nums)
    xor = 0 
    for i in range(n):
        xor = xor ^ nums[i]
    print("The element that appears once is "+str(xor)) 

nums2 = [1,2,2,3,3,4,4]
get_element_appearing_once(nums2)