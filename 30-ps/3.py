
"""
Given an array of integers, count the number of occurrences of the maximum number

"""
def max_occure(arr):
    max=arr[0]
    count=0
    for i in range(0,len(arr)):
        if max<arr[i]:
            max=arr[i]
    for j in range(0,len(arr)):
        if arr[j]==max:
            count+=1
    print(count)
max_occure([35,7,9,35,0,35,2,35])