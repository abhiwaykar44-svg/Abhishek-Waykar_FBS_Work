n = int(input("Enter a number: "))
i = 2
count = 0

for i in range(i,n):
    if n % i == 0:
        count+=1
    i +=1

if count == 0 and n > 1:
    print("Prime number")
else:
    print("Not a prime number")
    