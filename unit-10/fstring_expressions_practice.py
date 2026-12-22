
# Creating price and quantity variables
price = 3500.50
quantity = 4

# Calculating total using an f-string expression
total = price * quantity

# Displaying the result to two decimal places
print("===== PURCHASE SUMMARY =====")
print(f"Price per item: ₦{price:.2f}")
print(f"Quantity: {quantity}")
print(f"Total cost: ₦{price * quantity:.2f}")

