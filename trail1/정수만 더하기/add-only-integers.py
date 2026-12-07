a = input()
cnt = 0

for i in a:
    if i.isdigit() == True:
        i = int(i)
        cnt += i

print(cnt)