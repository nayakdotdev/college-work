# Boolean Masking and Logical Operations:
# Generate a NumPy array of 30 random integers in the range 1 to 100.
# Using Boolean masking and logical operations, perform the following tasks:
# a. Extract all numbers greater than 50.
# b. Extract all numbers divisible by 3.
# c. Extract numbers that are greater than 25 and less than 75.
# d. Replace all numbers less than 20 with zero.
# e. Identify numbers that are either divisible by 5 or greater than 80.
# f. Count the number of elements satisfying each condition.

import numpy as np
arr=np.random.randint(1,101,30)
print("Original Array:",arr)
a=arr[arr>50]
print("Greater than 50:",a)
b=arr[arr%3==0]
print("Divisible by 3:",b)
c=arr[(arr>25)&(arr<75)]
print("Between 25 and 75:",c)
arr[arr<20]=0
print("Modified Array:",arr)
e=arr[(arr%5==0)|(arr>80)]
print("Divisible by 5 or greater than 80:",e)
print("Count > 50:",len(a))
print("Count divisible by 3:",len(b))
print("Count between 25 and 75:",len(c))
print("Count divisible by 5 or > 80:",len(e))
print("Count less than 20:",np.sum(arr==0))