# Write a Python program to compare storing fixed-length vs. variable-length strings
# in a file.
# - Save a string in fixed length (20 characters padded with spaces).
# - Save another string in variable length.
# Read both back and explain the storage difference.
# Input:
# String: "Python"
# Output:
# Fixed length storage: 'Python ' (20 bytes)
# Variable length storage: 'Python' (6 bytes).

s="Python"
fixed=s.ljust(20)
with open("fixed.txt","w") as f:
    f.write(fixed)
with open("variable.txt","w") as f:
    f.write(s)
with open("fixed.txt","r") as f:
    a=f.read()
with open("variable.txt","r") as f:
    b=f.read()
print(f"Fixed length storage: '{a}' ({len(a)} characters)")
print(f"Variable length storage: '{b}' ({len(b)} characters)")