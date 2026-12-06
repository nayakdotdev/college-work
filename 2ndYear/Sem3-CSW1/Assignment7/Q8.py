# Create a Python program that:
# 1. Randomly selects 100 letters from 'a' to 'z' using random.choice()
# 2. Counts how many times each letter appears
# 3. Calculates frequency of each letter (frequency / 100)

import random
import string
letters=[random.choice(string.ascii_lowercase) for i in range(100)]
freq={c:letters.count(c) for c in string.ascii_lowercase}
print("Letter\tCount\tFrequency")
for k,v in freq.items():
    print(f"{k}\t{v}\t{v/100:.2f}")