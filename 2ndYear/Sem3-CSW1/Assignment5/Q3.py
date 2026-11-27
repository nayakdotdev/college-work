# Write a program that uses the with keyword to handle files safely. The program
# should open a file called poem.txt, write a short poem into it, and then automatically
# close the file without explicitly calling close(). After writing, reopen the file in read
# mode and print the poem line by line.
# Input:
# L1, L2
# Roses are red,
# Violets are blue,
# Python is fun,
# And so are you.
# Output:
# Poem written to file successfully.
# Reading back from poem.txt:
# Roses are red,
# Violets are blue,
# Python is fun,
# And so are you.

poem=["Roses are red,\n","Violets are blue,\n","Python is fun,\n","And so are you.\n"]
with open("poem.txt","w") as f:
    f.writelines(poem)
print("Poem written to file successfully.")
with open("poem.txt","r") as f:
    print("Reading back from poem.txt:")
    for line in f:
        print(line,end="")