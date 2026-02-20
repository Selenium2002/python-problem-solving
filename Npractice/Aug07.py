# Find the longest consecutive subsequence of elements in an array. 
# For example, this array A=[2, 5, 3, 9, 1, 4, 6] has a maximum length of consecutive elements = 6 as
# The longest consecutive subsequence is [1, 2, 3, 4, 5, 6]
set1 = set()
def get_longest_consecutive_length(arr):
    max_consecutive_length = 0
    len_arr = len(arr)
    
    for i in range(len_arr):
        set1.add(arr[i])

    for i in set1:
        counter1=0
        if set1.__contains__(i-1):
            continue
        else:
            j=1
            while set1.__contains__(i+j):
                     counter1 +=1
                     max_consecutive_length = max(counter1,max_consecutive_length)
                     j+=1
    print(max_consecutive_length+1)
    return max_consecutive_length


arr =[91, 5, 2, 8, 7, 3, 6]
get_longest_consecutive_length(arr)




