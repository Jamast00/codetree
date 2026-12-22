a, b = map(int, input().split())

# Please write your code here.

def gkatn0(n):
    for j in range(2,n):
        if n%j == 0:
            return False
    return True

def gkatn(n):
    cnt = 0
    for i in str(n):
        cnt += int(i)
    return cnt

cnt1 = 0

for i in range(a,b+1):
    if gkatn(i)%2 == 0 and gkatn0(i) == True:
        cnt1 += 1

print(cnt1)