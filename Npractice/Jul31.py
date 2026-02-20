
bin_equiv = ""
def dec_to_binary(dec_num):
    global bin_equiv
    while dec_num > 0:
        bin_equiv = str(dec_num % 2) + bin_equiv
        dec_num//=2
    print(bin_equiv)


def dec_to_binary_recursive(dec_num):
    if dec_num > 1:
        dec_to_binary_recursive(dec_num//2)
    global bin_equiv
    bin_equiv +=str(dec_num % 2)
    print(bin_equiv)



#dec_to_binary(17)
dec_to_binary_recursive(19)

