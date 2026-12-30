
"""Given a number, check if it's a prime number or not. 
"""
def prime(number):
    count=0
    last=number//2
    for i in range(2,last):
        if number%i==0:
            count=1
    if count==0:
        print("prime")
    else:
        print("not prime")
prime(113)
