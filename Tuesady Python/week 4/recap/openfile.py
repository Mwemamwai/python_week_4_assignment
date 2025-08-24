
file = open ("randomfile.pdf", "w") # Opens the file in read mode
content="This is my file\n" # Writes to the file
file.write (content.upper()) # Writes the content in uppercase


# reading a file
file = open ("randomfile.pdf", "r") # Opens the file in read mode
data = file.readlines()
print (data) # Prints the data
#appending content to a file
file = open ("randomfile.pdf", "a") # Opens the file in append mode
file.write ("Invite Mwesh and Luccie to the party\n") # Appends to the file

# error handling
try:
    file = open ("randomfile.txt", "r") # Opens the file in read mode
    content = file.read()
    print (content) 
except FileNotFoundError:
    print("File not found")
finally:
    print(" File Execution completed")

