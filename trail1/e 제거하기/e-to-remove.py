s = input()

if "e" in s:
    i = s.find("e")
    s = s[:i]+s[i+1:]
print(s)