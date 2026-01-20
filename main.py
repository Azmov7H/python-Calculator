

# Calculator 
def calculator():
    num1 = int(input("Enter first number: "))
    op = input("Enter operation (+, -, *, /): ")
    num2 = int(input("Enter second number: "))
    
    if op == "+":
        result = num1 + num2
    elif op == "-":
        result = num1 - num2
    elif op == "*":
        result = num1 * num2
    elif op == "/":
        result = num1 / num2 if num2 != 0 else "Error: Division by zero"
    else:
        result = "Error: Invalid operation"
    
    print(f"Result: {result}")


# Run calculator
calculator()

