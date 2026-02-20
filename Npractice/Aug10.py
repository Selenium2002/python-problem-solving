# The two sum problem states that to find the indicies of the elements that when add up give the target value.
# A = [2, 7, 11, 15] and the target is 9, then it is required to return [0, 1] as 2 + 7 = 9.

# Brute force solution
def two_sum_brute_force(arr,target):
    len_arr = len(arr)
    flag_done = False
    list_result = []
    for i in range(len_arr):
        local_sum = 0
        for j in range(len_arr):
            if arr[i] + arr[j] == target:
                list_result.append(i)
                list_result.append(j)
                flag_done = True
                break
        if flag_done: break
    print(list_result)

def two_sum_sol1(arr,target):
    list_result =[]
    for i in range(len(arr)):
        search_for = target - arr[i]
        for j in range(len(arr)):
            if arr[j] == search_for:
                list_result.extend([i,j])
                return list_result     


arr = [20, 70, 7, 2]
target = 9
#two_sum_brute_force(arr,target)
print(two_sum_sol1(arr,target))