"""
Implement Binary search and print the number 
of comparisons done to find the element. Assume you start the comparison from the middle element (5 marks)."""
def binary(arr,t):
    low=arr[-1]
    hight=arr[0]
    comparision=0
    while low<=hight:
        mid=low+hight//2
        comparision+=1
        if arr[mid]==t:
            print(comparision)
            return
        elif arr[mid]<t:
            hight=mid-1

        elif arr[mid]>t:
            low=mid+1
    print(comparision)
binary([9,8,7,6,5,4,3,2,],7)