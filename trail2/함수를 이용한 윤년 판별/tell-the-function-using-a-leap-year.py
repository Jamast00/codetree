y = int(input())

# Please write your code here.
def plus(n):
    if n%4 != 0:
        return "false"
    if n%100 == 0 and n%400 != 0:
        return "false"
    return "true"

print(plus(y))