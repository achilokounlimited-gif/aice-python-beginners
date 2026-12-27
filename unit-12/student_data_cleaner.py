
# Registration Containing Messy Raw Data   
raw_name = " MOSES AcHiloko "
raw_email = " ACHILOKO@gmail.com "
raw_phone = " 080-3043-91-66 "

# Cleaning  and format each field through Method Chaining
clean_name = raw_name.strip().title()
clean_email = raw_email.strip().lower()
clean_phone = raw_phone.strip().replace("-", "").replace(" ", "")

# Printing the cleaned Result profile
print("====This is Clean Result Profile====")
print(f"Name: {clean_name}")
print(f"Email: {clean_email}")
print(f"Phone: {clean_phone}")

# Validation check for All
print("===Please Confirm Correct Information===")
print(f"Name length valid (>3): {len(clean_name) > 3}")
print(f"Email contains @: {'@' in clean_email}")
print(f"Phone length valid (11): {len(clean_phone) == 11}")

