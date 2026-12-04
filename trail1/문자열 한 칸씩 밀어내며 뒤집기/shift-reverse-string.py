s, q = input().split()
q = int(q)

# Please write your code here.
for i in range(q):
    n = int(input())
    if n == 1:
        s = s[1:]+ s[0]
        print(s)
    if n == 2:
        s = s[len(s)-1] + s[:len(s)-1]
        print(s)
    if n == 3:
        s = s[::-1]
        print(s)