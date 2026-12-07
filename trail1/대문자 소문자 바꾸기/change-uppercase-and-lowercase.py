s = input()

for i in s:
    if i >= 'A' and i <= 'Z':
        print(i.lower(), end = "")
    else:
        print(i.upper(), end = "")