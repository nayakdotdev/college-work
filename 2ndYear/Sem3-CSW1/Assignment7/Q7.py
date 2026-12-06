# Create a Python program that:
# 1. Initializes a list of 52 cards represented as integers 0–51
# 2. Uses random.shuffle() to shuffle the deck
# 3. Deals the first 5 cards

import random
deck=list(range(52))
random.shuffle(deck)
cards=deck[:5]
print("Shuffled Deck:",deck)
print("First 5 Cards:",cards)