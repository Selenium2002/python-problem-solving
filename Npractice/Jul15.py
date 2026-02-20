# Write a recursive function that computes the sum of squares of the decimal digits of a number n.
# sumOfSquares(123) = 14 = 1 squared + 2 squared + 3 squared. 
# The idea here is to separate the decimal digits of the number i.e. hundreds,tens, and ones.
# Getting the separate decimal digits can be achieved by using the modulus operator and getting
# the quotient and the remainder of each pass. 

def sumOfSquares(n):
    if len(str(n)) == 1:
        return pow(n,2)
    else:
         # return the quotient + sumOfSquares(remainder)
         return pow(int(n / pow(10,len(str(n))-1)),2) + sumOfSquares(n % pow(10,len(str(n))-1))
    
#ss = sumOfSquares(23404)
#print(ss)

# Write a recursive function that computes the sum of even number less than or equal to a given integer. 
# sumOfEven(8) = sumOfEve(9) = 20 = 0 + 2 + 4 + 6 + 8

def sumOfEvens(n):
    #Base cases
    if n == 0 or n == 1:
        return 0
    if n == 2:
        return 2
    else:
        if n % 2 == 0:
            return sumOfEvens(n-1) + n
        else:
            return sumOfEvens(n-1)

n = 9 
print(sumOfEvens(n))






