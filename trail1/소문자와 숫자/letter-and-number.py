s = input()

for i in s:
    if i.isalpha() == True:
        print(i.lower(), end = "")
    elif i.isdigit() == True:
        print(i, end="")