
try:
    # Ask the user for two numbers
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    # Divide two numbers
    result = num1 / num2

    print("Result:", result)

except ValueError:
    print("Invalid input! Please enter numbers only.")

except ZeroDivisionError:
    print("Cannot divide by zero!")

finally:
    print("Calculator execution completed.")
