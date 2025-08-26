# Input numbers and operator from the user
num1 = float(input("Enter first number: "))
op = input("Enter operator (+, -, *, /): ")
num2 = float(input("Enter second number: "))

# Perform the calculation based on the operator
if op == "+":
    print(num1 + num2)
elif op == "-":
    print(num1 - num2)
elif op == "/":
     print(num1 / num2)
elif op == "*":
    print(num1 * num2)
else:
    print("Invalid operator. Please enter +, -, *, or /.")
