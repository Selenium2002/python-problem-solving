# Calculating PIE

#PIE = 4 ( 1 - 1/3 + 1/5 - 1/7 + 1/9)

def PIE(up_to_value):
    sum_pos_terms = 0
    sum_neg_terms = 0

    up_to_index =int((up_to_value + 1)/2)

    for i in range(1,up_to_index,2):
        sum_pos_terms += 1/(2*i -1)
    for j in range(2,up_to_index,2):
        sum_neg_terms += 1/(2*j -1)

    return 4*(sum_pos_terms-sum_neg_terms)

#print(PIE(99999999))

# Normalize the values of an array. To normalize the values of an array, divide all the elements of the array by the greatest value in the array.

def normalize_array(arr):
    arr_len = len(arr)
    greatest_element = arr[0]
    for i in range (arr_len):
        if arr[i] > greatest_element:
            greatest_element = arr[i]
    for j in range (arr_len):
        arr[j] = arr[j]/greatest_element
    
    print(arr)

arr = [2,4,6,8,10]
#normalize_array(arr)

def reverse_elements(arr,start_index,end_index):
    temp = arr[start_index]
    arr[start_index] = arr[end_index]
    arr[end_index] = temp
    print(arr)

#reverse_elements(arr,1,3)

def linearSearch(arr,lower,upper,key):
    flag_found = False
    target_index = -5
    for i in range(lower,upper+1):
        if key == arr[i]:
            flag_found = True
            target_index = i
    if flag_found:
        return target_index
    else:
        return -1
        
print(linearSearch(arr,1,3,6))




