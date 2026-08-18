num = int(input("Enter a number: "))

temp = num
sum = 0
count = 0
while temp > 0:
    count = count + 1
    temp = temp // 10

temp = num
while temp > 0:
    digit = temp % 10
    sum = sum + digit ** count
    temp = temp // 10

if sum == num:
    print("It is an Armstrong Number")
else:
    print("It is not an Armstrong Number")
