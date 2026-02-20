# Finding the sum of multiples of five that are less than or equal to a given value. 
# For 17, 0 + 5 + 10 + 15 =30
# For 8, 0 + 5 = 5
def sumOf5(n):
    # Get the closest multiple of 5
    closest_multiple5 = int(n/5) * 5
    sum5 = 0
    for i in range (0,closest_multiple5+1,5):
        sum5+=i 
    print(sum5)

#sumOf5(17)
#sumOf5(8)
#sumOf5(10)

def ackerman(m,n):

    if m == 0:
        return n+1
    
    elif n == 0 and m > 0:
        return ackerman(m-1,1)
    
    elif m>0 and n>0:
        return ackerman(m-1,ackerman(m,n-1))

#print(ackerman(2,2))

def find_substring_in_string(sub,str):
    len_sub = len(sub)
    len_str = len(str)
    match_found = False
    target_index = -1
    

    for i in range(len_str):
        sub_local =""
        for j in range(i,i+len_sub):
            sub_local+=str[j]
            if sub_local ==sub:
                match_found = True
                target_index = i
                break
        if match_found ==True:
            print("Found")
            print(target_index)
            break
    print (sub_local)

find_substring_in_string("at","banana")
    

    
    
    

    


