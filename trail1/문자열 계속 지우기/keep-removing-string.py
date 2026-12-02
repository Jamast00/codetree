a = input()
b = input()

# Please write your code here.

while b in a:
    idx = a.find(b)
    a = a[:idx]+a[idx+len(b):]

print(a)
