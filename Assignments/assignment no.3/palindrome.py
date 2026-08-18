num = int(input('enter the 3 digit number'))

hundred = num // 100
unit = num % 10

if hundred == unit:
    print("is a Palindrome")
else:
    print(" is not a Palindrome")