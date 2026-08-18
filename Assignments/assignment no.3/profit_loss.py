c_price = float(input("Enter Cost Price: "))
s_price = float(input("Enter Selling Price: "))

if s_price > c_price:
    profit = s_price - c_price
    print(f"Profit = {profit}")

elif c_price > s_price:
    loss = c_price - s_price
    print(f"Loss = {loss}")

else:
    print("No Profit, No Loss")