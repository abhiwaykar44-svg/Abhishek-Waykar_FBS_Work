feet = float(input("Enter the feet: "))
inches = float(input("Enter the inches: "))

total_meters = (feet * 0.3048) + (inches * 0.0254)

total_centimeters = total_meters * 100

print("Distance in meters =", total_meters)
print("Distance in centimeters =", total_centimeters)