# Find the leaders in an array.
# A leader element in an array is the element which is greater than each element to its right. 
# For example,if A=[16,17,4,3,5,2], 16 is not a leader as it is not greater than one of the elements to its right i.e. 17. 
# 17 is a leader because non of the elements to its right is greater than it. 
# The last element is always a leaders as there is no elements to its right.

def find_leaders(arr):
    len_arr = len(arr)
    res=[]
    for i in range(len_arr):
        for j in range(i+1,len_arr):
            if arr[j]>arr[i]:
                break
        else: # for ...else --> The else block will run only after the loop is finished. If the loop is stopped by
            # a break statement, 
            # then the else block will not be executed.
            res.append(arr[i])
    print(res)


def find_leaders_optimized(arr):
    len_arr = len(arr)
    res=[]
    res.append(arr[len_arr-1])
    max_element_right = arr[len_arr-1]
    for i in range(len_arr-2,0,-1):
        if arr[i] > max_element_right:
            res.append(arr[i])
        max_element_right = max(max_element_right,arr[i])
        
    print(res)


arr = [16,17,4,3,5,2]
find_leaders(arr)
find_leaders_optimized(arr)
