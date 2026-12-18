import math

def print_menu():
    print("\n========================================")
    print("       UTILITY CALCULATOR")
    print("========================================")
    print("\nSelect an operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Modulus (%)")
    print("6. Power (Exponentiation)")
    print("7. Square Root")
    print("8. View Calculation History")
    print("9. Exit")

def show_history(history):
    print("\n--- Calculation History ---")
    if not history:
        print("No calculations performed yet.")
    else:
        for record in history:
            print(record)

def calculate(choice, num1, num2=None):
    if choice == "1":
        result = num1 + num2
        return result, f"{num1} + {num2} = {result}"
    if choice == "2":
        result = num1 - num2
        return result, f"{num1} - {num2} = {result}"
    if choice == "3":
        result = num1 * num2
        return result, f"{num1} * {num2} = {result}"
    if choice == "4":
        if num2 == 0:
            raise ZeroDivisionError("Error: Division by zero is not allowed.")
        result = num1 / num2
        return result, f"{num1} / {num2} = {result}"
    if choice == "5":
        if num2 == 0:
            raise ZeroDivisionError("Error: Modulus by zero is not allowed.")
        result = num1 % num2
        return result, f"{num1} % {num2} = {result}"
    if choice == "6":
        result = num1 ** num2
        return result, f"{num1} ** {num2} = {result}"
    if choice == "7":
        if num1 < 0:
            raise ValueError("Error: Cannot calculate the real square root of a negative number.")
        result = math.sqrt(num1)
        return result, f"Square root of {num1} = {result}"

def main():
    history = []

    while True:
        print_menu()
        choice = input("\nEnter your choice (1-9): ")

        if choice == "9":
            print("Thank you for using the Utility Calculator!")
            break
        if choice == "8":
            show_history(history)
        elif choice in ("1", "2", "3", "4", "5", "6", "7"):
            try:
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: ")) if choice != "7" else None
                result, operation = calculate(choice, num1, num2)
                print("\nResult:", result)
                history.append(operation)
            except ZeroDivisionError as exc:
                print(exc)
            except ValueError as exc:
                msg = str(exc) if str(exc).startswith("Error:") else "Error: Please enter valid numerical values."
                print(msg)
        else:
            print("Invalid choice! Please select from 1 to 9.")

if __name__ == "__main__":
    main()


    