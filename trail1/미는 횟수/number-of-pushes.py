a = input()
b = input()
k = True
n = 0

while a != b:
    a = a[-1]+a[:-1]
    n += 1
    if n > 100:
        k = False
        break

print(-1 if k == False else n)