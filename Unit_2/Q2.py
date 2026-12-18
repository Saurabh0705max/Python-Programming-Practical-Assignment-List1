import math

history = []

while True:

    print("\n1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Power")
    print("6. Square Root")
    print("7. Logarithm")
    print("8. Sine")
    print("9. Cosine")
    print("10. History")
    print("0. Exit")

    choice = input("Enter choice: ")

    if choice == "0":
        break

    try:

        if choice == "10":
            print(history)
            continue

        a = float(input("Enter number: "))

        if choice in ["1", "2", "3", "4", "5"]:
            b = float(input("Enter second number: "))

        if choice == "1":
            result = a + b

        elif choice == "2":
            result = a - b

        elif choice == "3":
            result = a * b

        elif choice == "4":
            result = a / b

        elif choice == "5":
            result = math.pow(a, b)

        elif choice == "6":
            if a < 0:
                raise ValueError("Negative square root")
            result = math.sqrt(a)

        elif choice == "7":
            result = math.log(a)

        elif choice == "8":
            result = math.sin(math.radians(a))

        elif choice == "9":
            result = math.cos(math.radians(a))

        else:
            print("Invalid choice")
            continue

    except ZeroDivisionError:
        print("Cannot divide by zero")

    except ValueError as e:
        print("Invalid input:", e)

    except OverflowError:
        print("Number is too large")

    else:
        print("Result:", result)
        history.append(result)

    finally:
        print("Calculation completed")
