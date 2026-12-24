text = input()
pattern = input()

# Please write your code here.
def gkatn1(a, b):
    for i in range(len(a)):
        if a[i:i+len(b)] == b:
            return i
    return -1
print(gkatn1(text,pattern))