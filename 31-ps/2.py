"""
Given two arrays, emp_names and salary, where emp_names[i] represents the name of an employee and salary[i] represents their corresponding salary, find and print the name of the employee who earns the maximum salary.

You can assume that both arrays have the same length.

Sample Input 1:
emp_names = ["Arun", "Priya", "Rahul", "Sneha"]
salary = [25000, 45000, 30000, 50000]
Sample Output 1:
Sneha

"""
def max_salary_emploee(arr1,arr2):
    max=arr1[0]
    index=0
    for i in range(0,len(arr1)):
        if arr1[i]>max:
            max=arr1[i]
            index=i
    print(arr2[index])
max_salary_emploee([25000, 45000, 30000, 50000],["Arun", "Priya", "Rahul", "Sneha"])