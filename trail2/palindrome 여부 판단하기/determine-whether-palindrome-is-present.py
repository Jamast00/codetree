A = input()

# Please write your code here.
def palindrome(str1):
    if str1 == str1[::-1]:
        return "Yes"
    else:
        return "No"

print(palindrome(A))