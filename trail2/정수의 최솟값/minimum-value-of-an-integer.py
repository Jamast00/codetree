a, b, c = map(int, input().split())

# Please write your code here.

def min(a,b,c):
    if a >= b:
        if c>=b:
            return b
        elif b>c:
            return c
    elif b >= a:
        if c>=a:
            return a
        elif b > c:
            return c
print(min(a,b,c))