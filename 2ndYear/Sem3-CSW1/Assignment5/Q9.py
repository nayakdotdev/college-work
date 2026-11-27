# Write a program to demonstrate the difference between Big Endian and Little
# Endian byte ordering using the struct module. Store the same integer in both formats
# and display the raw byte sequences.
# Input:
# 1025
# Output:
# Little Endian: b'\x01\x04'
# Big Endian: b'\x04\x01'.

import struct
n=int(input("Enter an integer: "))
little=struct.pack("<H",n)
big=struct.pack(">H",n)
print("Little Endian:",little)
print("Big Endian:",big)