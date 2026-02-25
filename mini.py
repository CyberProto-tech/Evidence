operator = input("Enter an operator (+ - * /): ")
try:
    num1 = float(input("Enter 1st Number: "))
    num2 = float(input("Enter 2nd Number: "))
except ValueError:
    print("Invalid number input")
    raise SystemExit(1)

if operator == "+":
    result = num1 + num2
elif operator == "-":
    result = num1 - num2
elif operator == "*":
    result = num1 * num2
elif operator == "/":
    if num2 == 0:
        print("Error: Division by zero")
        raise SystemExit(1)
    result = num1 / num2
else:
    print("Invalid operator")
    raise SystemExit(1)

# Round result to 3 significant figures (standard rounding)
formatted = f"{result:.3g}"
print(f"The result is: {formatted}")