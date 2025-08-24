file =open('newfile.pdf', 'w')
content=(' Hello World! .Today is extremely cold\n')
file.write(content)
# reading a file
#file = open('newfile.pdf', 'r')
#data = file.read()
#print(data)

#appending content to a file
#file = open('newfile.pdf', 'a')
#file.write(' Invite Mwema to the party\n.')


# error handling with try-except
   
try: 
    file = open('newfile.pdf', 'r')
    content = file.read()
    print(content)
except FileNotFoundError:
    print(" file not found")
finally:
    file.close()