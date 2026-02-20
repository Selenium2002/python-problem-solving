# Rearrange an array of a mix of positive and negative numbers. 
# Input array = [-1,3,2,-4,-7,5,3]
# After rearranging array = [3,-1,2,-4,5,-7,3] 
# One positive then one negative. 
# Number of positive and negative values may be different. 
# The remaining values should be added to the end of the array in their respective order without any change. 

def rearrange_arr(arr):
    len_arr = len(arr)
    pos_arr=[]
    neg_arr=[]
    for i in range(len_arr):
        if arr[i] > 0:
            pos_arr[i] = arr[i]
        else:
            neg_arr[i] = arr[i]
    len_pos_arr = len(pos_arr)
    len_neg_arr = len(neg_arr)

    for i in range(min(len_pos_arr,len_neg_arr)):
        arr[2*i] = pos_arr[i]
        arr[2*i+1] = neg_arr[i]

    for i in range(min(len_pos_arr,len_neg_arr),max(len_pos_arr,len_neg_arr)):
        if len_pos_arr>len_neg_arr:
            arr[i] = pos_arr[i]
        else:
            arr[i] = neg_arr[i]

    print(arr)

arr = [-1,3,2,-4,-7,5,3]
rearrange_arr(arr)




 