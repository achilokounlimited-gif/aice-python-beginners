
# Creating Exchange rates Variable
NGN_TO_USD = 0.00063
NGN_TO_KES = 0.082
NGN_TO_GBP = 0.00051

# Collecting the  amount from the user Using Float
amount = float(input("Enter amount in Naira (NGN): "))

# Converting Naira to other currencies
usd = amount * NGN_TO_USD
kes = amount * NGN_TO_KES
gbp = amount * NGN_TO_GBP

# Displaying conversion results
print("=== Display Exchange rate for this Amount ===")
print(f"NGN {amount:,.2f} is equal to:")
print(f"USD ${usd:,.2f}")
print(f"KES {kes:,.2f}")
print(f"GBP £{gbp:,.2f}")

