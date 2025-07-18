'''Description: Create a Python program that reads a
text file and counts the number of words in it.

Task 3: Word Counter

Read the content of a file
Split the content into words and count them
Handle exceptions, such as file not found '''
try:
   text= open ("Nouman.txt","r")
   reading=text.read()
   brake=reading.split()
   length=len(brake)
   text.close()
   print(f"Total words: {length}")
except FileNotFoundError:
   print("Sorry, Your find was not found !")   