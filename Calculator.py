def get_number(prompt):
    """Get a valid float number from the user"""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("❌ Invalid input! Please enter a valid number.")


def get_operation():
    """Get a valid operation from the user"""
    valid_operations = ["+", "-", "*", "/"]
    while True:
        op = input("Enter operation (+, -, *, /): ")
        if op in valid_operations:
            return op
        print("❌ Invalid operation! Choose from +, -, *, /")


def calculate(num1, num2, operation):
    """Perform calculation based on the operation"""
    if operation == "+":
        return num1 + num2
    elif operation == "-":
        return num1 - num2
    elif operation == "*":
        return num1 * num2
    elif operation == "/":
        if num2 == 0:
            return "❌ Error! Division by zero."
        return num1 / num2


def main():
    """Main calculator logic"""
    num1 = get_number("Enter the first number: ")
    operation = get_operation()
    num2 = get_number("Enter the second number: ")

    result = calculate(num1, num2, operation)
    print("✅ Calculated Result:", result)


# Program execution starts here
main()
