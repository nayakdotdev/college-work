# Multiple Inheritance
# Write a Python program using three classes, Person, Student, and Sports, to
# demonstrate multiple inheritance. The classes should initialize the student's name, roll
# number, branch, sport name, and score, respectively. Create a derived class Result that
# inherits from all three classes and initializes their attributes using their constructors.
# Include a method to display all student and sports details. Create a Result object and
# display the details.

class Person:
    def __init__(self,name):
        self.name=name
class Student:
    def __init__(self,roll,branch):
        self.roll=roll
        self.branch=branch
class Sports:
    def __init__(self,sport,score):
        self.sport=sport
        self.score=score
class Result(Person,Student,Sports):
    def __init__(self,name,roll,branch,sport,score):
        Person.__init__(self,name)
        Student.__init__(self,roll,branch)
        Sports.__init__(self,sport,score)
    def display(self):
        print(f"Name: {self.name}")
        print(f"Roll Number: {self.roll}")
        print(f"Branch: {self.branch}")
        print(f"Sport: {self.sport}")
        print(f"Score: {self.score}")
r=Result("Sanket",101,"CSE","Cricket",85)
r.display()