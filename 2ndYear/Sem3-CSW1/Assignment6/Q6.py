# Write a Python program to demonstrate the role of the __new__ method in object
# creation, especially when working with immutable objects. Create a class that
# overrides __new__ to print a message, create the instance manually using
# object.__new__(), and then use __init__ to print another message during
# initialization. Also show how __new__ can be used to modify the value of an
# immutable object (such as an integer) at creation time. Create objects and observe how
# __new__ executes before __init__ and how it controls the creation of immutable
# types.

class Demo:
    def __new__(cls):
        print("__new__ called: Object created")
        return object.__new__(cls)
    def __init__(self):
        print("__init__ called: Object initialized")
obj=Demo()
class MyInt(int):
    def __new__(cls,value):
        print("__new__ called for integer")
        return super().__new__(cls,value+10)
n=MyInt(5)
print("Modified Integer:",n)