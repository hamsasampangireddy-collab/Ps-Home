"""
Find GCD between 3 numbers (5 marks)"""
def gcd(a,b,c):
    sec=0
    temp2=0
    small2=c

    if a>b:
        big=a
        small=b
    else:
        big=b
        small=a
    while small>0:
        temp=small
        small=big%small
        big=temp
        sec=temp
    while small2>0:
        temp2=small2
        small2=big%small2
        big=temp2
    print(temp2)
gcd(30,45,70)
   


    
        

    
    
    









