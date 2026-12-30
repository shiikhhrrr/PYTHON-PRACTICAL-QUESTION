
class BankAccount:
    total_accounts = 0
    interest_rate = 0.04

    def __init__(self, account_no, name, balance=0):
        if not self.validate_account_number(account_no):
            raise ValueError("Invalid account number")

        self._account_no = account_no
        self.name = name
        self.__balance = float(balance)
        self.history = ["Account opened"]

        BankAccount.total_accounts += 1

    @staticmethod
    def validate_account_number(number):
        return number.isdigit() and 6 <= len(number) <= 12

    @classmethod
    def update_interest_rate(cls, rate):
        if rate < 0:
            raise ValueError("Invalid rate")
        cls.interest_rate = rate

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Invalid amount")

        self.__balance += amount
        self.history.append(f"Deposited {amount}")

    def withdraw(self, amount):
        if amount <= 0 or amount > self.__balance:
            raise ValueError("Insufficient balance")

        self.__balance -= amount
        self.history.append(f"Withdrawn {amount}")

    def transfer(self, other, amount):
        self.withdraw(amount)
        other.deposit(amount)
        self.history.append("Transfer completed")

    def get_balance(self):
        return self.__balance


accounts = {}

while True:
    print("\n1 Create Account")
    print("2 Deposit")
    print("3 Withdraw")
    print("4 Transfer")
    print("5 Check Balance")
    print("6 Update Interest")
    print("7 Transaction History")
    print("0 Exit")

    ch = input("Enter choice: ")

    try:
        if ch == "0":
            break

        elif ch == "1":
            no = input("Account number: ")
            name = input("Name: ")
            balance = float(input("Opening balance: "))

            accounts[no] = BankAccount(no, name, balance)
            print("Account created")

        elif ch in ["2", "3", "5", "7"]:
            no = input("Account number: ")
            acc = accounts[no]

            if ch == "2":
                acc.deposit(float(input("Amount: ")))

            elif ch == "3":
                acc.withdraw(float(input("Amount: ")))

            elif ch == "5":
                print("Balance:", acc.get_balance())

            elif ch == "7":
                print(*acc.history, sep="\n")

        elif ch == "4":
            a = input("From account: ")
            b = input("To account: ")
            amount = float(input("Amount: "))

            accounts[a].transfer(accounts[b], amount)
            print("Transfer successful")

        elif ch == "6":
            rate = float(input("New interest rate: "))
            BankAccount.update_interest_rate(rate)
            print("Interest updated")

        else:
            print("Invalid choice")

    except (ValueError, KeyError) as e:
        print("Error:", e)

print("Total Accounts:", BankAccount.total_accounts)
