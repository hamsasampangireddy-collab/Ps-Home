"""

Given a list of integers, print the sum of numbers between two integers a and b. Assume a < b
	Input
	Array = [4, 1, 4, 8, 2, 4, 10, 1]
	a = 3
	b = 7
	
	Numbers between 3 and 7 are 4, 4, 4
	Answer is 4 + 4 + 4 = 12
	Output: 12 [5 marks]
"""
def sum(arr,a,b):
    sum=0
    for i in range(0,len(arr)):
        if arr[i]>a and arr[i]<b:
            sum+=arr[i]
    print(sum)
sum([4, 1, 4, 8, 2, 4, 10, 1],3,7)
