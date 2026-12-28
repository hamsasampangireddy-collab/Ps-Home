"""
Implement Binary search and print the number of comparisons done to find the element. Assume you start the comparison from the middle element (5 marks).
"""
def binary(arr,t):
    low=arr[0]
    hight=len(arr)-1
    comparision=0
    while low<=hight:
        mid=low+hight//2
        comparision+=1
        if arr[mid]==t:
            print(comparision)
            return
        elif arr[mid]>t:
            hight=mid-1
        elif arr[mid]<t:
            low=mid+1
binary([2,4,5,6,7,8,9],7)
