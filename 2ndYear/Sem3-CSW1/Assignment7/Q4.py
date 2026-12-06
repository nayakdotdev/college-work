# Write a Python program that generates 5,000 random integers between 0 and 9 using
# random.randint(0, 9).
# Create a frequency table showing how many times each digit (0–9) appears and
# compute the ratio of actual hits to expected hits (n/10).

import random
nums=[random.randint(0,9) for i in range(5000)]
expected=5000/10
print("Digit\tFrequency\tRatio")
for i in range(10):
    n=nums.count(i)
    print(f"{i}\t{n}\t\t{n/expected:.3f}")