M, D = map(int, input().split())

# Please write your code here.

def gkatn1(a,b):
    if a == 1 or a == 3 or a == 5 or a == 7 or a == 8 or a == 10 or a == 12:
        if b>=1 and b <= 31:
            return "Yes"
        else:
            return "No"
    elif a == 4 or a == 6 or a == 9 or a == 11:
        if b>=1 and b <= 30:
            return "Yes"
        else:
            return "No"
    elif a == 2:
        if b>=1 and b <= 28:
            return "Yes"
        else:
            return "No"
    else:
        return "No"

print(gkatn1(M,D))