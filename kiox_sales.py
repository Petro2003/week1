# A simple command-line "Budget Helper" for small businesses.

def add_numbers():
    """
    Allows the user to add multiple numbers together.
    The user can keep entering numbers until they type 'petro'.
    """
    total = 0.0
    print("\nEnter numbers to add. Type 'petro' when finished.")
    while True:
        user_input = input("Enter a number: ")
        if user_input.lower() == 'petro':
            break
        try:
            number = float(user_input)
            total += number
        except ValueError:
            print("Invalid input. Please enter a valid number or 'petro'.")
    print(f"\nTotal: {total:,.2f} TZS\n")

def subtract_numbers():
    """
    Subtracts one number from another.
    """
    try:
        start_value = float(input("\nEnter the starting value: "))
        subtract_value = float(input("Enter the value to subtract: "))
        result = start_value - subtract_value
        print(f"\nResult: {result:,.2f} TZS\n")
    except ValueError:
        print("Invalid input. Please enter valid numbers.\n")

def multiply_numbers():
    """
    Multiplies two numbers.
    """
    try:
        num1 = float(input("\nEnter the first number (e.g., quantity): "))
        num2 = float(input("Enter the second number (e.g., unit price): "))
        result = num1 * num2
        print(f"\nResult: {result:,.2f} TZS\n")
    except ValueError:
        print("Invalid input. Please enter valid numbers.\n")

def divide_numbers():
    """
    Divides one number by another.
    Handles potential division by zero errors.    """
    try:
        num1 = float(input("\nEnter the total profit: "))
        num2 = float(input("Enter the number of partners to divide by: "))
        if num2 == 0:
            print("Error: Cannot divide by zero.\n")
        else:
            result = num1 / num2
            print(f"\nResult per partner: {result:,.2f} TZS\n")
    except ValueError:
        print("Invalid input. Please enter valid numbers.\n")

def main_menu():
    """
    Displays the main menu and handles user choices.
    """
    while True:
        print("--- Budget Helper Menu ---")
        print("1. Add (Total Sales)")
        print("2. Subtract (Discounts/Expenses)")
        print("3. Multiply (Quantity x Price)")
        print("4. Divide (Profit Split)")
        print("5. Exit")
        
        choice = input("\nEnter your choice (1-5): ")

        if choice == '1':
            add_numbers()
        elif choice == '2':
            subtract_numbers()
        elif choice == '3':
            multiply_numbers()
        elif choice == '4':
            divide_numbers()
        elif choice == '5':
            print("\nThank you for using the Budget Helper. Goodbye!\n")
            break
        else:
            print("Invalid choice. Please select a number from 1 to 5.\n")

if __name__ == "__main__":
    main_menu()









