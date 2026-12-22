a, b = map(int, input().split())

# Please write your code here.

def gkatn(n,k):
    cnt = 1
    for i in range(k):
        cnt *= n
    return cnt

print(gkatn(a,b))