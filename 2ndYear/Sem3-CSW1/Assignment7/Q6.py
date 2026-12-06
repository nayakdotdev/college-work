# Write a Python function that simulates spinning a 6-segment wheel (segments
# numbered 1 to 6) 2,000 times.
# Use random.randint(1, 6) to generate results.
# After simulation, print:
# 1. Count of each segment
# 2. Probability of each segment
# 3. The segment with the highest appearance
# 4. The segment with the lowest appearance

import random
def spin_wheel():
    results=[random.randint(1,6) for i in range(2000)]
    freq={i:results.count(i) for i in range(1,7)}
    print("Segment\tCount\tProbability")
    for k,v in freq.items():
        print(f"{k}\t{v}\t{v/2000:.3f}")
    print("Highest Appearance:",max(freq,key=freq.get))
    print("Lowest Appearance:",min(freq,key=freq.get))
spin_wheel()