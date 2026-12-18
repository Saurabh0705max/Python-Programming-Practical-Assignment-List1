operations = 0

def fibonacci(n):
    if n <= 1:
        return n

    return fibonacci(n-1) + fibonacci(n-2)


def factorial(n):
    if n <= 1:
        return 1

    return n * factorial(n-1)


def recursive_sum(numbers):
    if not numbers:
        return 0

    return numbers[0] + recursive_sum(numbers[1:])


def show(name, course="Python"):
    global operations
    operations += 1

    print("Name:", name)
    print("Course:", course)


while True:

    print("\n1. Fibonacci")
    print("2. Factorial")
    print("3. List Operations")
    print("4. Recursive Sum")
    print("0. Exit")

    choice = input("Enter choice: ")

    if choice == "0":
        break

    elif choice == "1":

        n = int(input("Enter number: "))

        for i in range(n):
            print(fibonacci(i), end=" ")

    elif choice == "2":

        n = int(input("Enter number: "))
        print("Factorial:", factorial(n))

    elif choice == "3":

        numbers = list(map(int, input("Enter numbers: ").split()))

        clean = list(filter(lambda x: x >= 0, numbers))

        even = list(filter(lambda x: x % 2 == 0, clean))

        squared = list(map(lambda x: x*x, even))

        print("Original:", numbers)
        print("Clean:", clean)
        print("Even:", even)
        print("Squared:", squared)

    elif choice == "4":

        numbers = list(map(int, input("Enter numbers: ").split()))

        print("Sum:", recursive_sum(numbers))

    show("Student", course="Python")

    print("Operations:", operations)
