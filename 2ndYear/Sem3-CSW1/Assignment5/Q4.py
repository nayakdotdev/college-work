# Write a program to read a text file line by line and count:
# - The total number of lines.
# - The total number of words.
# - The total number of characters.
# Print these counts as the output.
# Input:
# Python is great.
# It makes coding simple.
# Output:
# Number of lines: 2
# Number of words: 6
# Number of characters: 38

text="Python is great.\nIt makes coding simple."
with open("data.txt","w") as f:
    f.write(text)
with open("data.txt","r") as f:
    lines=f.readlines()
line_count=len(lines)
word_count=sum(len(line.split()) for line in lines)
char_count=sum(len(line) for line in lines)
print(f"Number of lines: {line_count}")
print(f"Number of words: {word_count}")
print(f"Number of characters: {char_count}")