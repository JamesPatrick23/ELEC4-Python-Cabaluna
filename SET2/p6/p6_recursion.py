
# Name: James Patrick Cabaluna
# Section: IV-BSIT-C
# Activity: P6 - Recursion Toolkit
# Date: November 30, 2026


# Main Menu
def main():
    while True:
        print("\n===== RECURSION TOOLKIT =====")
        print("1. Factorial")
        print("2. Fibonacci")
        print("3. Sum of Numbers")
        print("4. Search in List")
        print("5. Exit")

        choice = input("Enter your choice: ").strip()

        # Factorial
        if choice == "1":
            try:
                number = int(input("Enter a number: "))

                if number < 0:
                    print("Error: Please enter a non-negative number.")
                else:
                    print("Factorial:", factorial(number))

            except ValueError:
                print("Error: Please enter a valid integer.")

        # Fibonacci
        elif choice == "2":
            try:
                number = int(input("Enter the number of terms: "))

                if number < 1:
                    print("Error: Please enter at least 1 term.")
                else:
                    print("Nth Fibonacci number:", fibonacci(number - 1))
                    print("First", number, "Fibonacci terms:")

                    for i in range(number):
                        print(fibonacci(i), end=" ")

                    print()

            except ValueError:
                print("Error: Please enter a valid integer.")

        # Sum of Numbers
        elif choice == "3":
            try:
                number = int(input("Enter a number: "))

                if number < 0:
                    print("Error: Please enter a non-negative number.")
                else:
                    print("Sum:", sum_numbers(number))

            except ValueError:
                print("Error: Please enter a valid integer.")

        # Search in List
        elif choice == "4":
            items = input("Enter list items separated by commas: ").split(",")
            items = [item.strip() for item in items]

            target = input("Enter the value to search: ").strip()

            if search(items, target):
                print(target, "was found in the list.")
            else:
                print(target, "was not found in the list.")

        # Exit
        elif choice == "5":
            print("Thank you for using the Recursion Toolkit!")
            break

        else:
            print("Invalid choice. Please select 1 to 5.")


# 1. Factorial Function
# Base case: If n is 0 or 1, return 1.
# Recursive call: factorial(n - 1)
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)


# 2. Fibonacci Function
# Base case: If n is 0, return 0. If n is 1, return 1.
# Recursive call: fibonacci(n - 1) + fibonacci(n - 2)
def fibonacci(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)


# 3. Sum Numbers Function
# Base case: If n is 0, return 0.
# Recursive call: sum_numbers(n - 1)
def sum_numbers(n):
    if n == 0:
        return 0
    else:
        return n + sum_numbers(n - 1)


# 4. Search Function
# Base case: If the list is empty, return False.
# Recursive call: search(items[1:], target)
def search(items, target):
    if len(items) == 0:
        return False
    elif items[0] == target:
        return True
    else:
        return search(items[1:], target)


# Run the Program
if __name__ == "__main__":
    main()
