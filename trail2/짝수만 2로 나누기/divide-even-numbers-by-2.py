n = int(input())
arr = list(map(int, input().split()))

# Please write your code here.

def gkatn1(_list):
    for i in range(len(_list)):
        if _list[i]%2 == 0:
            _list[i] = _list[i]//2
    return _list

gkatn1(arr)
for i in arr:
    print(i, end = " ")