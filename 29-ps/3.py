"""
You are given the Electricity Meter Reading for the N months inside a list.
 You need to find out the Final Bill Amount for the three months.

"""

def total_bill(arr):
    total=0
    for i in range(0,len(arr)):
        if arr[i] <= 100:
            bill = arr[i] * 8
        elif arr[i] <= 300:
            first_100 = 100 * 8
            remaining = (arr[i] - 100) * 12
            bill = first_100 + remaining
        else:
            first_100 = 100 * 8
            next_200 = 200 * 12
            remaining = (arr[i] - 300) * 15
            bill = first_100 + next_200 + remaining
        total= total+ bill
    print(total)

total_bill([350,150,200])