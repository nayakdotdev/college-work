# You are given a list of 8 student names. Write a Python program that uses
# random.shuffle() to randomly rearrange the students and assign them into 4 project
# teams (Team A, B, C, D), each containing 2 students. Print the team assignments.
# Example Output:
# Team A: John, Riya
# Team B: Meera, Amit
# Team C: Rahul, Zara
# Team D: Sneha, Kunal 

import random
students=["John","Riya","Meera","Amit","Rahul","Zara","Sneha","Kunal"]
random.shuffle(students)
teams=["A","B","C","D"]
for i in range(4):
    print(f"Team {teams[i]}: {students[2*i]}, {students[2*i+1]}")