start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))
no = int(input("Enter the number to divide by: "))

print("Numbers divisible by", no, "are:")

for i in range(start, end + 1):
    if i % no == 0:
        print(i)