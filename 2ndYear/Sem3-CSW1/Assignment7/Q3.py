# Simulate rolling two six-sided dice 10,000 times using random.randint(1, 6).
# Count how often each sum (2–12) appears and compute simulated probabilities.

import random
counts={i:0 for i in range(2,13)}
for i in range(10000):
    d1=random.randint(1,6)
    d2=random.randint(1,6)
    counts[d1+d2]+=1
print("Sum\tFrequency\tProbability")
for s,c in counts.items():
    print(f"{s}\t{c}\t\t{c/10000:.4f}")