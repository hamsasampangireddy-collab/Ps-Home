def binary_search(arr, target):
    low =0
    high = len(arr)-1
    comparisons=0

    while low <= high:
        mid = (low + high)//2
        comparisons += 1

        if target == arr[mid]:
           
            print(comparisons)
            return
        elif target < arr[mid]:
            high = mid - 1
        else:
            low = mid + 1

binary_search([1, 2, 3, 5, 7, 8], 7)