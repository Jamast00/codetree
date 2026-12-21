n = int(input())
k = str(n)
# Please write your code here.
cnt = 0

for i in k:
    cnt += int(i)

def magic(n):
    if n%2 == 0 and cnt%5 == 0:
        return "Yes"
    else:
        return "No"

print(magic(n))