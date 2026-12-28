# Demonstrating order of operations

print("===ORDER OF OPERATIONS===")
print("-------------------------")

# Calculation Without Bracket
result_without_bracket = 10 + 5 * 2
print(f"10 + 5 * 2 = {result_without_bracket}")

# Calculation With Bracket
result_with_bracket = (10 + 5) * 2
print(f"(10 + 5) * 2 = {result_with_bracket}")

print("Without Bracket:", result_without_bracket)
print("With Bracket:", result_with_bracket)

# Score tracker using augmented assignment operators

print("=== SCORE TRACKER ===")
print("-------------------------")

score = 50
print("Starting score:", score)

# Using augmented assignment operators +(Addition)
score += 20
print("After adding 20 points:", score)

# using augmented assignment operators -(Deduct) 
score -= 10
print("After deducting 10 points:", score)

# Using augmented assignment operators *(Multiplying)score
score *= 2
print("After multiplying by 2:", score)

# Using augmented assignment operators /(Dividing)score
score /= 4
print("After dividing by 4:", score)

print("Final score:", score)

