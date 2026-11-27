# Write a Python program to create a text file named students.txt and store the names of
# five students in it. After writing, open the file in read mode and display its contents on
# the screen. Your program should ensure proper file handling (open, write, read, and
# close). Use the with keyword for safer file operations.
# Input:
# ["Alice", "Bob", "Charlie", "David", "Eva"]
# Output:
# File 'students.txt' created successfully.
# Contents of the file:
# Alice
# Bob
# Charlie
# David
# Eva.

students=["Alice","Bob","Charlie","David","Eva"]
with open("students.txt","w") as f:
    for s in students:
        f.write(s+"\n")
print("File 'students.txt' created successfully.")
with open("students.txt","r") as f:
    print("Contents of the file:")
    print(f.read(),end="")