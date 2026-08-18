total =0
for i in range(1, 6):
    age = int(input(f"Enter age of person {i}: "))
    ticket = float(input(f"Enter ticket amount of person {i}: "))

    if age < 12:
        amount = ticket - (ticket * 30 / 100)
    elif age > 59:
        amount = ticket - (ticket * 50 / 100)
    else:
        amount = ticket

    total = total + amount

print("Total ticket amount =", total)
