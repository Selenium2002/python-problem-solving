# Taylor series

import math
e = math.e
#print(pow(e,3))

def factorial_fn(n):
    #Base case
    if n == 1 or n == 0:
        return 1
    else: 
        return n * factorial_fn(n-1) 
def power_fn(x,n):
    y = x
    if n ==0:
        return 1
    for i in range(1,n):
       y = y * x
       #print(y)
    return y
def exp_fn(x,delta_error):
    true_value = pow(math.e,x)
    computed_value =0
    number_of_terms_taken = 1
    for i in range(0,70):
        computed_value+=pow(x,i)/factorial_fn(i)
        if abs(computed_value-true_value) < delta_error:
            break
        number_of_terms_taken+=1

    print(computed_value)
    print(true_value)
    print(number_of_terms_taken)

exp_fn(3,0.005871744616239738)

#print(power_fn(3,2))

def taylor_exp_fn(x,number_of_terms):
    delta = math.inf
    actual_value = power_fn(math.e,x)
    computed_value = 0
    for i in range(number_of_terms):
        computed_value = computed_value + power_fn(x,i)/factorial_fn(i)

    delta = abs(computed_value-actual_value)
    print(delta)

taylor_exp_fn(3,11)

