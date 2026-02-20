# Find the greatest common divisor of two given integers.
import math
def get_gcd(first_num,second_num):
    while second_num!=0:
        first_num , second_num = second_num , first_num % second_num

    print(first_num)

get_gcd(4,40)


# Find the value of tan(x) taking N terms of its equivaluent Taylor's serier.
# tan(x) = x + x2/2! + x3/3! + x4/4! + .......

def fact_fn(n):
    #Base case
    if n == 1 or n == 0:
        return 1
    return n * fact_fn(n-1)

def pow_fn(base1,exp1):
    if exp1 == 0:
        return 1
    temp = base1
    for i in range(exp1-1):
        temp = base1 * temp

    return temp

def tanx(x_rad,num_terms):
    calc_value_tanx = 0
    for i in range(num_terms):
        calc_value_tanx += pow_fn(x_rad,i+1)/fact_fn(i+1)
    return calc_value_tanx


print(fact_fn(0))
print(pow_fn(2,10))
print(tanx(math.pi,3))