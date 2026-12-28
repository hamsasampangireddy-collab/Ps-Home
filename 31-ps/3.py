"""
Given an array containing the marks of students, print all the marks greater than or equal to 40.

Input: [25, 65, 80, 35, 90, 40]

Output: [65, 80, 90, 40]

"""
def marks(arr,mark):
    marks_list=[]
    for i in range(0,len(arr)):
        if arr[i]>=40:
            marks_list.append(arr[i])
    print(marks_list)
marks([25, 65, 80, 35, 90, 40],40)


        
               
       
