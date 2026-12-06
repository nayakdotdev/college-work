# Design a Python program that simulates tossing a fair coin 1,000 times using
# random.choice(["H","T"]) or equivalent.
# Count Heads and Tails, compute probabilities, and display results.

import random
flips=[random.choice(["H","T"]) for i in range(1000)]
heads=flips.count("H")
tails=flips.count("T")
p_heads=heads/1000
p_tails=tails/1000
print("Total Tosses: 1000")
print(f"Heads: {heads}")
print(f"Tails: {tails}")
print(f"Probability of Heads: {p_heads:.3f}")
print(f"Probability of Tails: {p_tails:.3f}")