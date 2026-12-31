"""Find the second maximum in an array
 of integers assume all elements are unique and no element is repeated again."""
def second_max(arr):
    max1=arr[0]
    max2=arr[0]
    temp=0
    for i in range(0,len(arr)):
        if arr[i]>max1:
            max2=max1
            
            max1=arr[i]
        elif arr[i] > max2 and arr[i]!= max1:
            max2 = arr[i]
    print(max2)
second_max([27,34,7,9,23,54])

