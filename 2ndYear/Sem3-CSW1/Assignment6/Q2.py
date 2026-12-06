# Create a class called Animal with an __init__ method. The constructor should take
# name and species as arguments and assign them to instance variables of the object.
# Add a __str__ method to the class which should return a string in the format
# "Lucy(Cat)". When an Animal object is printed, it should display the name and
# species in a readable format.

class Animal:
    def __init__(self,name,species):
        self.name=name
        self.species=species
    def __str__(self):
        return f"{self.name}({self.species})"
a=Animal("Lucy","Cat")
print(a)