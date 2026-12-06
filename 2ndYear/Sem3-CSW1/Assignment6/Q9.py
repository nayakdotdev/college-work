# Single Inheritance
# Write a Python program using two classes, Employee and Manager, to demonstrate
# single inheritance. The Employee class should initialize employee name and basic
# salary using a constructor and include a method to display these details. The Manager
# class should inherit from Employee, initialize an additional attribute department using
# super().__init__(), and override the display method to display all employee details.
# Create a Manager object and display its details.

class Employee:
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
    def display(self):
        print(f"Name: {self.name}")
        print(f"Basic Salary: {self.salary}")
class Manager(Employee):
    def __init__(self,name,salary,department):
        super().__init__(name,salary)
        self.department=department
    def display(self):
        print(f"Name: {self.name}")
        print(f"Basic Salary: {self.salary}")
        print(f"Department: {self.department}")
m=Manager("John",50000,"IT")
m.display()