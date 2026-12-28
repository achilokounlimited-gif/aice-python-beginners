# Simulating the distribution of items among groups

total_items =  fifty = 50
number_of_groups = 6

# Calculating complete shares
items_per_group = total_items // number_of_groups

# Calculating leftover items
leftover_items = total_items % number_of_groups

print("ITEM DISTRIBUTION")
print("-------------------------")
print(f"This is the Total items: {total_items}")
print(f"The Number of groups is: {number_of_groups}")
print(f"The Items per group is: {items_per_group}")
print(f"This is the Leftover items: {leftover_items}")

# Checking  whether a number is even or odd
number = 25

if number % 2 == 0:
    print(f"Number {number} is an even number.")
else:
    print(f"Number {number} is an odd number.")

