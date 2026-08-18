n = int(input("Enter a number: "))
sum = 0
for i in range(1, n):
    if n % i == 0:
        sum +=i

if sum == n:
    print('it is perfect no.')
else:
    print('it not perfect no.')