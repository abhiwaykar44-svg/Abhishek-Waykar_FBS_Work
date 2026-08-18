n1 = int(input("Enter starting number: "))
n2 = int(input("Enter ending number: "))

print('No.div 7 and mul by 5:')

for i in range(n1, n2 + 1):
    if i % 7 == 0 and i % 5 == 0:
        print(i)