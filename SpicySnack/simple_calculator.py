"""
Pseudocode

Input first number
Input second number
Input operator
If operator is +
    Add the numbers
Else if operator is -
    Subtract the numbers
Else if operator is *
    Multiply the numbers
Else if operator is /
    Divide the numbers
Display result

"""

first_number = float(input("Enter first number: "))
second_number = float(input("Enter second number: "))
operator = input("Enter operator (+, -, *, /): ")

if operator == "+":
    result = first_number + second_number
elif operator == "-":
    result = first_number - second_number
elif operator == "*":
    result = first_number * second_number
elif operator == "/":
    result = first_number / second_number
else:
    result = "Invalid operator"

print("Result:", result)
