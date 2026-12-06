# Design a Python program to simulate a ticket booking system for a cinema hall. Each
# ticket should have attributes such as movie name, show time, seat number, and ticket
# price. Use a constructor to initialize these attributes when creating a ticket. Implement
# methods to display ticket details and calculate the total price for multiple tickets.
# Simulate booking multiple tickets, display each ticket’s details, and show the total
# amount to be paid.

class Ticket:
    def __init__(self,movie,time,seat,price):
        self.movie=movie
        self.time=time
        self.seat=seat
        self.price=price
    def display(self):
        print(f"Movie: {self.movie}")
        print(f"Show Time: {self.time}")
        print(f"Seat Number: {self.seat}")
        print(f"Ticket Price: Rs.{self.price}")
        print()
    def total_price(tickets):
        return sum(t.price for t in tickets)
tickets=[]
n=int(input("Enter number of tickets: "))
for i in range(n):
    movie=input("Enter movie name: ")
    time=input("Enter show time: ")
    seat=input("Enter seat number: ")
    price=float(input("Enter ticket price: "))
    tickets.append(Ticket(movie,time,seat,price))
print("\nTicket Details:")
for t in tickets:
    t.display()
print("Total Amount: Rs.",Ticket.total_price(tickets))