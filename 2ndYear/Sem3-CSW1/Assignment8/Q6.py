# NumPy and the Sieve of Eratosthenes:
# Develop a Python program to identify all prime numbers up to a user-specified
# number N using NumPy and the Boolean masking approach based on the Sieve of
# Eratosthenes. Perform the following tasks:
# a. Create a Boolean array using NumPy to represent the candidate numbers.
# b. Eliminate non-prime numbers using the sieve technique.
# c. Extract and display all prime numbers up to N.
# d. Count the total number of prime numbers found.
# e. Compare the execution time of your NumPy-based implementation with a Python
# implementation using nested loops.

import numpy as np
import time
N=int(input("Enter N: "))
start=time.time()
prime=np.ones(N+1,dtype=bool)
prime[0:2]=False
for i in range(2,int(N**0.5)+1):
    if prime[i]:
        prime[i*i:N+1:i]=False
primes=np.where(prime)[0]
numpy_time=time.time()-start
print("Prime Numbers:",primes)
print("Total Primes:",len(primes))
start=time.time()
py_primes=[]
for i in range(2,N+1):
    is_prime=True
    for j in range(2,i):
        if i%j==0:
            is_prime=False
            break
    if is_prime:
        py_primes.append(i)
python_time=time.time()-start
print("Python Prime Count:",len(py_primes))
print(f"NumPy Execution Time: {numpy_time:.6f} seconds")
print(f"Python Execution Time: {python_time:.6f} seconds")