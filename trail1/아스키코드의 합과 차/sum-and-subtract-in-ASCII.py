w1, w2 = input().split()

if ord(w1) > ord(w2):
    print(ord(w1)+ord(w2), ord(w1)-ord(w2))
else:
    print(ord(w1)+ord(w2), ord(w2)-ord(w1))