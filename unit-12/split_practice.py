
# Creating a comma-separated string of African countries
countries = "Nigeria,Ghana,Kenya,Senegal,Egypt"

# Creating a date string
date = "26/12/2026"

# Spliting the countries
country_list = countries.split(",")

# Spliting the date
date_parts = date.split("/")

# Printing the countries
print("African Countries:")
print(country_list)

# Printing date components using indexes
day = date_parts[0]
month = date_parts[1]
year = date_parts[2]
print(f"Day: {day}, Month: {month}, Year: {year}")

