"""
Given an array of years, print all the years that are leap years. (5M) 
A year is a leap year if it meets either of these conditions 
Divisible by 400: Any year that can be divided evenly by 400 is a leap year (for example, 1600 and 2000).
Divisible by 4 and not by 100: Any year that is divisible by 4, as long as it is not divisible by 100, is a leap year (for example, 2004 or 2024). [1, 2, 3]

"""
def leep_year(years):
    for i in range(0,len(years)):
        if (years[i]%400==0) or (years[i]%4==0 and years[i]%100!=0):
            print(years[i])
leep_year([2000,2001,2398,3454,1600])