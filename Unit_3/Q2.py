class BankAccount:

    total_accounts = 0
    interest_rate = 0.04

    def __init__(self, account, name, balance):

        self._account = account
        self.name = name
        self.__balance = balance
        self.history = []

        BankAccount.total_accounts += 1

    @staticmethod
    def validate(account):
        return account.isdigit() and 6 <= len(account) <= 12

    @classmethod
    def update_interest(cls, rate):
        cls.interest_rate = rate

    def deposit(self, amount):

        if amount > 0:
            self.__balance += amount
            self.history.append("Deposit")
            print("Amount deposited")

    def withdraw(self, amount):

        if 0 < amount <= self.__balance:
            self.__balance -= amount
            self.history.append("Withdraw")
            print("Amount withdrawn")

        else:
            print("Insufficient balance")

    def transfer(self, other, amount):

        if 0 < amount <= self.__balance:
            self.__balance -= amount
            other.__balance += amount
            self.history.append("Transfer")
            print("Transfer successful")

        else:
            print("Insufficient balance")

    def display(self):
        print("Account:", self._account)
        print("Name:", self.name)
        print("Balance:", self.__balance)


accounts = {}

while True:

    print("\n1.Create Account")
    print("2.Deposit")
    print("3.Withdraw")
    print("4.Display")
    print("5.Transfer")
    print("0.Exit")

    ch = input("Enter choice: ")

    if ch == "0":
        break

    elif ch == "1":

        acc = input("Account number: ")

        if not BankAccount.validate(acc):
            print("Invalid account number")
            continue

        if acc in accounts:
            print("Account already exists")
            continue

        name = input("Enter name: ")
        balance = float(input("Enter balance: "))

        accounts[acc] = BankAccount(acc, name, balance)

    elif ch in ["2", "3", "4", "5"]:

        acc = input("Enter account number: ")

        if acc not in accounts:
            print("Account not found")
            continue

        obj = accounts[acc]

        if ch == "2":
            obj.deposit(float(input("Amount: ")))

        elif ch == "3":
            obj.withdraw(float(input("Amount: ")))

        elif ch == "4":
            obj.display()

        elif ch == "5":
            receiver = input("Receiver account: ")

            if receiver in accounts:
                obj.transfer(accounts[receiver],
                             float(input("Amount: ")))
            else:
                print("Receiver not found")

print("Total Accounts:", BankAccount.total_accounts)
