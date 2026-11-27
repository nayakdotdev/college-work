# Write a Python program that demonstrates the use of a file pointer (seek()). The
# program should:
# - Open a text file,
# - Read the first 10 characters,
# - Move the file pointer back to the beginning,
# - Read and print the entire file.
# Input:
# Hello Python World!
# Output:
# First 10 characters: Hello Pyth
# Full file contents after seek(): Hello Python World!

text="Hello Python World!"
with open("data.txt","w") as f:
    f.write(text)
with open("data.txt","r") as f:
    print("First 10 characters:",f.read(10))
    f.seek(0)
    print("Full file contents after seek():",f.read())