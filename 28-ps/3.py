"""
You are building a cart page for your website. The website sells (10 marks)
Mug - M - 500 INR Per piece
Jeans - J - 3000 INR Per piece
T shirt - T - 1500 INR Per piece
Pen - P - 10 INR Per piece

You need to calculate the total price of the cart based on the sample Input and output as items
are added on the cart
Sample Input [“M 3”, “J 1”, “T 2”]
Output
7500 INR
"""
def iteam(cart):
    total=0
    for i in range(0, len(cart)):
        a=cart[i][0]
        b=cart[i][-1]
        
        if a=="M":
            total+=500*int(b)
        elif a=="J":
            total+=3000*int(b)
        elif a=="T":
            total+=1500*int(b)
        elif a=="P":
            total+=10*int(b)
    print(total)






iteam(["M 3", "J 1", "T 2"])