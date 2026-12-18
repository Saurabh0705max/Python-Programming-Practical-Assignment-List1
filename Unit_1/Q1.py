import math

while True:
    print("\n1. Prime Number")
    print("2. Armstrong and Palindrome")
    print("3. GCD and LCM")
    print("4. Number Pyramid")
    print("0. Exit")

    choice = input("Enter choice: ")

    if not choice.isdigit():
        print("Invalid choice")
        continue

    choice = int(choice)

    if choice == 0:
        break

    elif choice == 1:
        n = int(input("Enter number: "))

        if n > 1:
            for i in range(2, int(math.sqrt(n)) + 1):
                if n % i == 0:
                    print("Not Prime")
                    break
            else:
                print("Prime Number")

            factors = []
            temp = n

            for i in range(2, temp + 1):
                while temp % i == 0:
                    factors.append(i)
                    temp //= i

            print("Prime Factors:", factors)
        else:
            print("Not Prime")

    elif choice == 2:
        n = int(input("Enter number: "))
        digits = str(n)

        total = sum(int(x) ** len(digits) for x in digits)

        print("Armstrong:", total == n)
        print("Palindrome:", digits == digits[::-1])

    elif choice == 3:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))

        gcd = math.gcd(a, b)
        lcm = abs(a * b) // gcd if gcd else 0

        print("GCD:", gcd)
        print("LCM:", lcm)

    elif choice == 4:
        rows = int(input("Enter rows: "))

        for i in range(1, rows + 1):
            for j in range(1, i + 1):
                print(j, end=" ")
            print()

    else:
        pass
        print("Invalid option")
