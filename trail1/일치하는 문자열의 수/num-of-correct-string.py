n, a = input().split()
n = int(n)
cnt = 0
for i in range(n):
    inp = input()
    if inp == a:
        cnt += 1
print(cnt)