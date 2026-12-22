a, o, c = input().split()
a = int(a)
c = int(c)

# Please write your code here.

def plus(a,c):
    return a+c
def minus(a,c):
    return a-c
def times(a,c):
    return a*c
def divide(a,c):
    return a//c

if o == "+":
    print(f'{a} + {c} = {plus(a,c)}')
elif o == "-":
    print(f'{a} - {c} = {minus(a,c)}')
elif o == "/":
    print(f'{a} / {c} = {divide(a,c)}')
elif o == "*":
    print(f'{a} * {c} = {times(a,c)}')
else:
    print("False")