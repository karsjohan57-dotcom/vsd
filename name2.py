name = []

with open("names.csv") as file:
    for line in file:
        name.append(line.rstrip())

for name in sorted(name, reverse=True):
    print(f"hello, {name}")







#name = input("What's your name? ")

#with open("names.txt", "a") as file:
    #file.write(f"{name}\n")