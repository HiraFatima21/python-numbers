
# Original values are strings
price = "1250.50"
qty = "3"

# Convert strings into numbers
price = float(price)
qty = int(qty)

# Calculate subtotal
subtotal = price * qty
print("Subtotal:", subtotal)

# Calculate 10% service charge
service_charge = subtotal * 0.10

# Calculate total
total = subtotal + service_charge
print("Total:", round(total, 2))

# Round total to a whole number
print("Rounded:", round(total))