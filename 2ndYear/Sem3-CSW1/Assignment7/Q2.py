# Write a Python program to generate 10 random strings, each of length 8, using only
# lowercase letters.
# Use random.randint() or random.choice() to pick characters.

import random
import string
for i in range(10):
    s="".join(random.choice(string.ascii_lowercase) for j in range(8))
    print(s)