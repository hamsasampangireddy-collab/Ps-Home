"""
Given a string, write a program to count and print the 
total number of vowels (a, e, i, o, u) present in the string. Consider both uppercase and lowercase vowels."""
def vowels(string):
    count=0
    for i in range(0,len(string)):
        if string[i]=="a" or string[i]=="e" or string[i]=="i" or string[i]=="o" or string[i]=="u":
            count+=1
    print(count)
vowels("alphabatical")
