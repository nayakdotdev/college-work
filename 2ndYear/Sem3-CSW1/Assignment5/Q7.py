# Write a Python program that performs direct binary read and write operations using
# the struct module. The program should save a list of integers into a binary file and
# then read them back to confirm correctness.
# Input:
# [10, 20, 30, 40, 50]
# Output:
# Integers written to binary file successfully.
# Integers read from file: [10, 20, 30, 40, 50].

import struct
nums=[10,20,30,40,50]
with open("data.bin","wb") as f:
    for n in nums:
        f.write(struct.pack("i",n))
print("Integers written to binary file successfully.")
res=[]
with open("data.bin","rb") as f:
    while data:=f.read(4):
        res.append(struct.unpack("i",data)[0])
print("Integers read from file:",res)