

# Student Mini Registration Form

# Collecting student information
name = input("Enter your full name: ").strip().title()
country = input("Enter your country: ").strip().title()
age = int(input("Enter your age: "))
gpa = float(input("Enter your GPA: "))

# Displaying registration summary
print()
print("=" * 40)
print("       STUDENT REGISTRATION SUMMARY")
print("=" * 40)

print(f"Full Name : {name}")
print(f"Country   : {country}")
print(f"Age       : {age} years")
print(f"GPA       : {gpa:.2f}")

print("=" * 40)
print("Registration completed successfully!")

