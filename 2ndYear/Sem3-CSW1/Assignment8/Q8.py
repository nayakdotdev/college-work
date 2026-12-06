# Row-wise and Column-wise Analysis of a Matrix:
# A university maintains marks obtained by students in five subjects. Generate a NumPy
# matrix of size 5 × 5, where each row represents a student and each column represents
# a subject. Generate random marks in the range 40 to 100.
# Perform the following operations:
# a. Calculate the total marks obtained by each student.
# b. Calculate the average marks of each student row-wise.
# c. Calculate the average marks obtained in each subject column-wise.
# d. Identify the student with the highest total marks.
# e. Identify the subject with the highest average marks.
# f. Create a new matrix by adding the student-wise totals as an additional column and
# subject-wise totals as an additional row.
# g. Return the final modified matrix and the highest-performing student and subject
# details in a dictionary.

import numpy as np
def analyze():
    marks=np.random.randint(40,101,(5,5))
    print("Marks Matrix:\n",marks)
    total=np.sum(marks,axis=1)
    avg=np.mean(marks,axis=1)
    sub_avg=np.mean(marks,axis=0)
    student=np.argmax(total)+1
    subject=np.argmax(sub_avg)+1
    row_total=np.append(marks,total.reshape(5,1),axis=1)
    final=np.vstack((row_total,np.append(np.sum(marks,axis=0),np.sum(total))))
    result={
        "Final Matrix":final,
        "Student Totals":total,
        "Student Averages":avg,
        "Subject Averages":sub_avg,
        "Highest Performing Student":f"Student {student}",
        "Highest Average Subject":f"Subject {subject}"
    }
    return result
result=analyze()
for key,value in result.items():
    print(f"\n{key}:\n{value}")