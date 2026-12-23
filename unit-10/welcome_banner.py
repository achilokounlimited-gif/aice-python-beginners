
# Building a terminal banner containing a repeated string as a border
# Creating a variable
developer_name = "Moses Achiloko"
course = "Python Programming"

# Creating a repeated string as a border
border = "=" * 45

# Displaying the welcome banner
print(border)
print("       WELCOME TO PYTHON PROGRAMMING")
print(border)

# Using an f-string containing a variable
print(f"Welcome, {developer_name}!")

# Using concatenation to create a label-and-value line
print("Course: " + course)

print(border)

