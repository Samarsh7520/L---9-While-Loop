n = int(input("Enter a Number: "))
reverse=0

temp = n
while temp>0:
    remen = temp%10
    reverse = remen + (reverse*10)
    temp = int(temp/10)

if reverse==n:
    print("It is a Palindrome Number")
else:
    print("It is not a Palindrome NUmber")