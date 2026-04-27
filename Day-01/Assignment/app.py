# Personal Calculator Program

# Take input from user
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

# Perform calculations
sum_result = num1 + num2
diff_result = num1 - num2
product_result = num1 * num2

# Handle division safely
if num2 != 0:
    division_result = num1 / num2
    floor_division_result = num1 // num2
else:
    division_result = "Undefined (division by zero)"
    floor_division_result = "Undefined (division by zero)"

# Display results
print(f"\nResults:")
print(f"Sum: {sum_result}")
print(f"Difference: {diff_result}")
print(f"Product: {product_result}")
print(f"Division: {division_result}")
print(f"Floor Division: {floor_division_result}")