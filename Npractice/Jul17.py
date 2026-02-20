# Find a substring in a string. If found, return the index of the first occurance; otherwise, return -1.

def find_substring_in_string(sub_str,str):
    index_of_first_occurance = -2
    match_counter =0
    ptr_substring = 0
    ptr_string =0
    len_str = len(str)
    len_sub_str=len(sub_str)

    while ptr_substring < len_sub_str and ptr_string < len_str:
        if sub_str[ptr_substring] == str[ptr_string] and match_counter == len_sub_str:
            break
        elif sub_str[ptr_substring] == str[ptr_string] and ptr_substring < len_sub_str-1:
            ptr_substring+=1
            ptr_string +=1
            match_counter +=1     
        else:
            ptr_string+=1
            match_counter = 0
    if match_counter==len_sub_str:
        index_of_first_occurance = ptr_string - len_sub_str
    else:
        index_of_first_occurance = -1

    print (index_of_first_occurance)

find_substring_in_string("an","banana")






