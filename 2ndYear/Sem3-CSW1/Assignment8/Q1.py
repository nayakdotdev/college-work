# Array Creation, Manipulation and Statistical Analysis:
# Create a NumPy array of 20 randomly generated integers in the range 10 to 100.
# Perform the following operations:
# a. Display the array, its shape, size and data type.
# b. Reshape the array into a 4 × 5 matrix.
# c. Calculate and display the sum, mean, median and standard deviation of the original
# array.
# d. Sort the original array in ascending and descending order.
# e. Create a copy of the array and modify the copy by adding 10 to each element.
# Verify that the original array remains unchanged.

import numpy as np
arr=np.random.randint(10,101,20)
print("Array:",arr)
print("Shape:",arr.shape)
print("Size:",arr.size)
print("Data Type:",arr.dtype)
matrix=arr.reshape(4,5)
print("4x5 Matrix:\n",matrix)
print("Sum:",np.sum(arr))
print("Mean:",np.mean(arr))
print("Median:",np.median(arr))
print("Standard Deviation:",np.std(arr))
print("Ascending Order:",np.sort(arr))
print("Descending Order:",np.sort(arr)[::-1])
copy=arr.copy()
copy+=10
print("Modified Copy:",copy)
print("Original Array:",arr)