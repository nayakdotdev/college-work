# Array Generation Using NumPy Functions:
# Design a Python program using NumPy to perform the following operations:
# a. Generate an array containing numbers from 10 to 50 with a step size of 5 using
# arange().
# b. Generate 10 equally spaced values between 0 and 100 using linspace().
# c. Create a 4 × 4 identity matrix using eye().
# d. Create a 3 × 4 array filled with zeros, ones and a constant value of 7 using
# appropriate NumPy functions.
# e. Generate a 3 × 3 array using fromfunction() such that each element is calculated as
# the sum of its row index and column index.

import numpy as np
a=np.arange(10,51,5)
print("Arange:",a)
b=np.linspace(0,100,10)
print("Linspace:",b)
c=np.eye(4)
print("Identity Matrix:\n",c)
print("Zeros:\n",np.zeros((3,4)))
print("Ones:\n",np.ones((3,4)))
print("Constant 7:\n",np.full((3,4),7))
e=np.fromfunction(lambda i,j:i+j,(3,3))
print("From Function:\n",e)