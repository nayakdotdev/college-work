# Design a Product class with name, price, and quantity attributes. Implement a class
# variable total_products_sold that keeps track of the total number of products sold
# across all instances. Create an instance method sell_product(amount) that decrements
# the quantity and increments total_products_sold. Also, implement a class method
# get_total_products_sold() that returns the value of total_products_sold.

class Product:
    total_products_sold=0
    def __init__(self,name,price,quantity):
        self.name=name
        self.price=price
        self.quantity=quantity
    def sell_product(self,amount):
        self.quantity-=amount
        Product.total_products_sold+=amount
    @classmethod
    def get_total_products_sold(cls):
        return cls.total_products_sold
p1=Product("Laptop",50000,10)
p2=Product("Mouse",500,20)
p1.sell_product(2)
p2.sell_product(5)
print("Laptop Quantity:",p1.quantity)
print("Mouse Quantity:",p2.quantity)
print("Total Products Sold:",Product.get_total_products_sold())