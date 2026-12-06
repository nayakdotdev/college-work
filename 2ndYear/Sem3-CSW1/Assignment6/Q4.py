# Write a Python program that defines a Car class with two attributes, make and model,
# and initialize them using a parameterized constructor (__init__(self, v1, v2)). Include
# getter and setter methods to access and modify these values. In the main part of the
# program, create two Car objects, one initialized with valid values and another
# initialized with None, display their details using the getter methods, then update the
# second object using the setter methods, and print the updated result.

class Car:
    def __init__(self,v1,v2):
        self.make=v1
        self.model=v2
    def get_make(self):
        return self.make
    def get_model(self):
        return self.model
    def set_make(self,v1):
        self.make=v1
    def set_model(self,v2):
        self.model=v2
c1=Car("Toyota","Fortuner")
c2=Car(None,None)
print("Car 1:",c1.get_make(),c1.get_model())
print("Car 2:",c2.get_make(),c2.get_model())
c2.set_make("Honda")
c2.set_model("City")
print("Updated Car 2:",c2.get_make(),c2.get_model())