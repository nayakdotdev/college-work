# Write a Python program to demonstrate file exception handling. The program should
# attempt to open a file named data.txt. If the file does not exist, display an error
# message like “Error: File not found.” instead of crashing. If the file exists, print its
# contents.
# Input:
# Case 1: data.txt does not exist
# Case 2: data.txt contains →
# Python is powerful.
# Output:
# Case 1:
# Error: File not found.
# Case 2:
# File opened successfully.
# Contents of data.txt:
# Python is powerful.

try:
    with open("data.txt","r") as f:
        print("File opened successfully.")
        print("Contents of data.txt:")
        print(f.read())
except FileNotFoundError:
    print("Error: File not found.")