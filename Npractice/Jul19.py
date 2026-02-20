# Decompose a given integer into its ones, tens,hundreds, etc.

def decompose_integer(int_num):
    while (int_num != 0):
        print(int(int_num%10))
        int_num = int(int_num/10)
#decompose_integer(985410)

def decompose_integer_recursive(int_num):
    local_int = int(int_num)
    #Base case
    if local_int == 0:
        return
    else:
        print(int(local_int%10))
        local_int = int(local_int / 10)
        decompose_integer_recursive(local_int)

    
decompose_integer_recursive(408)

