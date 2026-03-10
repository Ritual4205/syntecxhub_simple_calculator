# Simple Calculator - Command Line

# -------- Calculation Functions --------

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Cannot divide by zero"
    return a / b


# -------- Helper Functions --------

def clear():
    print("\nCalculator cleared\n")


def calculate(num1, num2, operator):
    if operator == "+":
        return add(num1, num2)

    elif operator == "-":
        return subtract(num1, num2)

    elif operator == "*":
        return multiply(num1, num2)

    elif operator == "/":
        return divide(num1, num2)

    else:
        return "Invalid operator"


# -------- Main Program --------

def main():

    while True:
        print("\n----- SIMPLE CALCULATOR -----")
        print("1. Perform Calculation")
        print("2. Clear")
        print("3. Exit")

        choice = input("Enter choice (1-3): ")

        if choice == "1":
            try:
                num1 = float(input("Enter first number: "))
                operator = input("Enter operator (+ - * /): ")
                num2 = float(input("Enter second number: "))

                result = calculate(num1, num2, operator)

                print("Result:", result)

            except ValueError:
                print("Invalid input! Please enter numeric values.")

        elif choice == "2":
            clear()

        elif choice == "3":
            print("Exiting calculator...")
            break

        else:
            print("Invalid choice! Please select 1-3.")


# Run program
main()