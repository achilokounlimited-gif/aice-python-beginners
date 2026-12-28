import math

# Monthly revenue in Nigerian Naira
monthly_revenue = [450000, 520000, 610000, 490000, 580000, 700000]

# Calculating total and average revenue
total = sum(monthly_revenue)
average = total / len(monthly_revenue)

# Using Built-in functions
highest = max(monthly_revenue)
lowest = min(monthly_revenue)
months = len(monthly_revenue)

# Using Math function
rounded_average = math.ceil(average)

# Printing Financial report
print("=" * 40)
print("       SIX-MONTH FINANCIAL REPORT")
print("=" * 40)

print(f"Total 6-month revenue: NGN {total:,.2f}")
print(f"Monthly average: NGN {average:,.2f}")
print(f"Rounded average: NGN {rounded_average:,.2f}")
print(f"Highest revenue: NGN {highest:,.2f}")
print(f"Lowest revenue: NGN {lowest:,.2f}")
print(f"Number of months: {months}")

print("=" * 40)
print("Financial report completed successfully!")

