a = [2,3,1]
b = reversed(a[:]) # Returns an iterator to the array in the reverse order.
print(a)
print(list(b)) # To print the element, cast the iterator into a list.

# Or loop through the iterator to print the items.
for item in reversed(a):
    print (item)

def reverse_array(arr):
    arr_len = len(arr)
    for i in range(int(arr_len/2)):
        arr[i],arr[arr_len-1-i] = arr[arr_len-1-i],arr[i]
    print(arr)

reverse_array([5,0,4,1,8])