# Improved Basic Calculator Program with Input Validation

def get_number(prompt):
    """Ask the user for a number until a valid one is entered."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("❌ Invalid input! Please enter a number.")

while True:
    print("\n--- Basic Calculator ---")
    
    # Get two numbers safely
    num1 = get_number("Enter the first number: ")
    num2 = get_number("Enter the second number: ")

    # Ask for the operation
    operation = input("Enter operation (+, -, *, /) or 'q' to quit: ").strip()

    # Quit option
    if operation.lower() == 'q':
        print("👋 Exiting calculator... Goodbye!")
        break

    # Perform calculation
    if operation == "+":
        result = num1 + num2
        print(f"{num1} + {num2} = {result}")

    elif operation == "-":
        result = num1 - num2
        print(f"{num1} - {num2} = {result}")

    elif operation == "*":
        result = num1 * num2
        print(f"{num1} * {num2} = {result}")

    elif operation == "/":
        if num2 != 0:
            result = num1 / num2
            print(f"{num1} / {num2} = {result}")
        else:
            print("❌ Error: Division by zero is not allowed.")
    else:
        print("⚠ Invalid operation! Please use +, -, *, /, or q.")
        # Improved Basic Calculator Program with Input Validation

def get_number(prompt):
    """Ask the user for a number until a valid one is entered."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("❌ Invalid input! Please enter a number.")

while True:
    print("\n--- Basic Calculator ---")
    
    # Get two numbers safely
    num1 = get_number("Enter the first number: ")
    num2 = get_number("Enter the second number: ")

    # Ask for the operation
    operation = input("Enter operation (+, -, *, /) or 'q' to quit: ").strip()

    # Quit option
    if operation.lower() == 'q':
        print("👋 Exiting calculator... Goodbye!")
        break

    # Perform calculation
    if operation == "+":
        result = num1 + num2
        print(f"{num1} + {num2} = {result}")

    elif operation == "-":
        result = num1 - num2
        print(f"{num1} - {num2} = {result}")

    elif operation == "*":
        result = num1 * num2
        print(f"{num1} * {num2} = {result}")

    elif operation == "/":
        if num2 != 0:
            result = num1 / num2
            print(f"{num1} / {num2} = {result}")
        else:
            print("❌ Error: Division by zero is not allowed.")
    else:
        print("⚠ Invalid operation! Please use +, -, *, /, or q.")