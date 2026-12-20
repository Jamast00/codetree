n = int(input())
cnt = 0
for i in range(n):
    k = int(input())
    cnt += k

ans=str(cnt)

print(ans[1:]+ans[0])