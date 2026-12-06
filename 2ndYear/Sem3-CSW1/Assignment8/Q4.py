# Array Slicing, Ordering and Modification:
# Create a NumPy array containing integers from 1 to 25 and reshape it into a 5 × 5
# matrix. Perform the following operations:
# a. Extract the second row and fourth column.
# b. Extract the submatrix containing the elements from rows 2 to 4 and columns 2 to 4.
# c. Extract all even numbers from the matrix.
# d. Sort the elements of the matrix in descending order.
# e. Add 100 to the elements located in the first and last rows.
# f. Identify and display all elements that are zero after the modification (if any).

import numpy as np
arr=np.arange(1,26).reshape(5,5)
print("Original Matrix:\n",arr)
print("Second Row:",arr[1])
print("Fourth Column:",arr[:,3])
print("Submatrix:\n",arr[1:4,1:4])
print("Even Numbers:",arr[arr%2==0])
print("Descending Order:",np.sort(arr.flatten())[::-1])
arr[0,:]+=100
arr[-1,:]+=100
print("Modified Matrix:\n",arr)
print("Zero Elements:",arr[arr==0])