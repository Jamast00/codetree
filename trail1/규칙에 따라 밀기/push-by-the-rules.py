a = input()
b = input()

for i in range(len(b)):
    if b[i] == "L":
        a = a[1:]+a[0]
    else:
        a = a[-1]+a[:-1]

print(a)