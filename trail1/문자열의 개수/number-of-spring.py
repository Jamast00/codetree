l = []
cnt = 0

while True:
    inpt = input()
    l.append(inpt)
    if inpt == '0':
        break
    cnt += 1

print(cnt)
for i in range(len(l)):
    if i%2 == 0:
        if l[i] == '0':
            break
        print(l[i])