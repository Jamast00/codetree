a, b = map(int, input().split())

# Please write your code here.
def gkatn(n):
    return n%2 == 0 or (n%10) == 5 or (n%3==0 and n%9 !=0) # 온전수인 경우

cnt = 0

for i in range(a,b+1):
    if gkatn(i) == False:
        cnt += 1

print(cnt)