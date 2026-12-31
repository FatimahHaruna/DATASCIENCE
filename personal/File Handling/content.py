
#Opening and closing a file
file = open('content.txt', 'r')
content = file.read()
print(content)
file.close()

file = open('content.txt', 'a')
content =file.write("\nFile handling is important in programming and Data Science.")
file.close()

with open('new.txt', 'w') as file:
    file.write("This is a smarter way to handle files in Python. It automatically closes the file after the block is executed.")