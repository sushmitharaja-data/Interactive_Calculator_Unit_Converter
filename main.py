from calculator import addition, subtraction, multiplication, division

from converter import (
    km_to_miles,
    miles_to_km,
    celsius_to_fahrenheit,
    fahrenheit_to_celsius,
    usd_to_inr,
    inr_to_usd
)

while True:

    print("\n===== INTERACTIVE CALCULATOR & UNIT CONVERTER =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. KM to Miles")
    print("6. Miles to KM")
    print("7. Celsius to Fahrenheit")
    print("8. Fahrenheit to Celsius")
    print("9. Exit")
    print("10. USD to INR")
    print("11. INR to USD")

    choice = input("Enter your choice: ")

    try:

        if choice == "1":
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            print("Result:", addition(a, b))

        elif choice == "2":
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            print("Result:", subtraction(a, b))

        elif choice == "3":
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            print("Result:", multiplication(a, b))

        elif choice == "4":
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            print("Result:", division(a, b))

        elif choice == "5":
            km = float(input("Enter kilometers: "))
            print("Miles:", round(km_to_miles(km), 2))

        elif choice == "6":
            miles = float(input("Enter miles: "))
            print("Kilometers:", round(miles_to_km(miles), 2))

        elif choice == "7":
            c = float(input("Enter Celsius: "))
            print("Fahrenheit:", round(celsius_to_fahrenheit(c), 2))

        elif choice == "8":
            f = float(input("Enter Fahrenheit: "))
            print("Celsius:", round(fahrenheit_to_celsius(f), 2))

        elif choice == "9":
            print("Thank you for using the program!")
            break

        elif choice == "10":
            amount = float(input("Enter USD amount: "))
            print("Amount in INR:", round(usd_to_inr(amount), 2))

        elif choice == "11":
            amount = float(input("Enter INR amount: "))
            print("Amount in USD:", round(inr_to_usd(amount), 2))

        else:
            print("Invalid choice! Enter 1 to 11.")

    except ValueError:
        print("Invalid input! Please enter a valid number.")

    except ZeroDivisionError:
        print("Error! Cannot divide by zero.")
