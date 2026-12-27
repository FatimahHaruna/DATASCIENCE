#Writing to a file
name = input("What is your name? ")
with open("names.txt", "a") as file:
    file.write(f"{name}\n")
# w- writes and wipes the file 
# a- appends to the file
# with- automatically closes the file after the block of code is executed

names = []
with open("names.txt", "r") as file:
    for line in file:
        names.append(line.strip())
    
for name in sorted(names):
    print(name)