# (a) Write a Python code that asks the user to enter a diary note and then attempts to
# create a text file named "diary.txt". Before writing, the program must check
# whether the file already exists; if it does, display a message informing the user that
# the file already exists and avoid overwriting any previous content. If the file does
# not exist, the program should create it and write the current date followed by the
# user's diary entry.
# (b) In a second part, write another Python code that attempts to open and read the
# contents of "diary.txt", displaying its full content on the screen; if the file is
# missing, the program should handle the error gracefully by printing an appropriate
# message such as "File not found. Please check the name.". Ensure both programs
# use proper file handling (including the with statement) and exception handling
# techniques.

from datetime import date
note=input("Enter your diary note: ")
try:
    with open("diary.txt","x") as f:
        f.write(str(date.today())+"\n")
        f.write(note)
    print("Diary saved successfully.")
except FileExistsError:
    print("File already exists. Cannot overwrite.")
try:
    with open("diary.txt","r") as f:
        print("Diary Contents:")
        print(f.read())
except FileNotFoundError:
    print("File not found. Please check the name.")