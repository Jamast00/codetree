a, b = map(int, input().split())

# Please write your code here.
def gkatn0(n):
    for j in str(n):
        if int(j)%3 == 0 and int(j) != 0:
            return True

def gkatn(n):
    return n%3 == 0 or gkatn0(n)

cnt = 0

for i in range(a,b+1):
    if gkatn(i):
        cnt += 1

print(cnt)