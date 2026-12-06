# Write a Python program to create an Image class with attributes imageWidth,
# imageHeight, and colorCode. The class should include a constructor (__init__) to
# initialize these values, setter methods to update them, getter methods to retrieve them,
# and an overridden __str__ method to display the image details in a readable format.
# Create two objects of the Image class, one using a default constructor and another
# using a parameterized constructor, and print the details of both objects.

class Image:
    def __init__(self,imageWidth=0,imageHeight=0,colorCode="None"):
        self.imageWidth=imageWidth
        self.imageHeight=imageHeight
        self.colorCode=colorCode
    def set_width(self,w):
        self.imageWidth=w
    def set_height(self,h):
        self.imageHeight=h
    def set_color(self,c):
        self.colorCode=c
    def get_width(self):
        return self.imageWidth
    def get_height(self):
        return self.imageHeight
    def get_color(self):
        return self.colorCode
    def __str__(self):
        return f"Width: {self.imageWidth}, Height: {self.imageHeight}, Color: {self.colorCode}"
img1=Image()
img2=Image(1920,1080,"RGB")
print("Default Image:",img1)
print("Parameterized Image:",img2)