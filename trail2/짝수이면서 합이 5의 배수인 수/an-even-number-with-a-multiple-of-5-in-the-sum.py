n = int(input())
k = str(n)
# Please write your code here.
cnt = 0

for i in k:
    cnt += int(i)

def magic(n):
    return n%2 == 0 and cnt%5 == 0

if magic(n) == True:
    print("Yes")
else:
    print("No")