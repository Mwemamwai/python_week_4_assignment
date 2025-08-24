file = open("practice.pdf", "w")
file.write("Hello World! Julius is excited to be member of PLP Community.\n")
file.close()

file = open("practice.pdf", "r")
data = file.read() 
print(data)

try: 
    file = open('practice.pdf', 'r')
    content = file.read()
    print(content)
except FileNotFoundError:
    print(" file not found")
