# Find the missing number in a sorted array. If the array is [1,2,4,5], 
# then the missing number is 3.

def get_missing_number_optimal1(nums,N):
    n = N-1
    xor1 = 0
    xor2 = 0
    for i in range(n):
        xor1 = xor1 ^ nums[i]
        xor2 = xor2 ^ (i+1)
    xor2 = xor2 ^ N
    missing_num = xor2 ^ xor1
    print(missing_num)


nums = [1,2,4,5]
get_missing_number_optimal1(nums,5)

xor1 = 0

for i in range(len(nums)):
    xor1 = xor1 ^ nums[i]

print(xor1)

# 0    = 0 0 0
# 1    = 0 0 1
# 2    = 0 1 0
# 4    = 1 0 0
# 5    = 1 0 1
#Xor1  = 0 1 0

# Xor works in a bitwise manner. For the output to be True i.e. 1, the two inputs of
# the  Xor must be different i.e. one is 0 and the other is 1. If, on the otherhand,
# both the inputs are similar i.e. either both are 0 or both are 1, then the
# output is 0.