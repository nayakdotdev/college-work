# Write a Python program using a Student class that stores a student’s name and roll
# number. The program should allow the user to enter how many students they want to
# add, take the details (name and roll) for each student through keyboard input, create a
# Student object for every entry, store all objects inside a list, and finally display the
# details of all students using a loop. 

class Student:
    def __init__(self,name,roll):
        self.name=name
        self.roll=roll
students=[]
n=int(input("Enter number of students: "))
for i in range(n):
    name=input("Enter name: ")
    roll=int(input("Enter roll number: "))
    students.append(Student(name,roll))
print("\nStudent Details:")
for s in students:
    print(f"Name: {s.name}, Roll Number: {s.roll}")