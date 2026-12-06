
from datetime import datetime


class BankAccount:

    def __init__(self, account_holder, balance, account_number):

        self.account_holder = account_holder
        self.__balance = balance
        self.account_number = account_number

        self.transaction_history = []

        self.transaction_history.append(
            "Account opened with €" + str(balance)
        )

    def deposit(self, amount):

        if amount > 0:

            self.__balance = self.__balance + amount

            print("Deposit successful!")

            self.add_transaction("Deposited €" + str(amount))

        else:
            print("Please enter a positive amount.")

    def withdraw(self, amount):

        if amount > 0 and amount <= self.__balance:

            self.__balance = self.__balance - amount

            print("Withdrawal successful!")

            self.add_transaction("Withdrawn €" + str(amount))

        else:
            print("Invalid amount or insufficient balance.")

    def display_balance(self):

        print("\nAccount Holder:", self.account_holder)
        print("Current Balance: €", round(self.__balance, 2))

    def get_balance(self):

        return self.__balance

    def add_transaction(self, transaction):

        current_time = datetime.now().strftime("%d-%m-%Y %H:%M")

        self.transaction_history.append(
            current_time + " - " + transaction
        )

    def show_transaction_history(self):

        print("\nTransaction History:")

        for transaction in self.transaction_history:
            print(transaction)

    def display_account_details(self):

        print("\nAccount Information:")

        print("Account Holder:", self.account_holder)
        print("Account Number:", self.account_number)
        print("Balance: €", round(self.__balance, 2))

        print("Number of Transactions:",
              len(self.transaction_history) - 1)

    def add_interest(self, rate):

        if rate > 0:

            interest = self.__balance * rate / 100

            self.__balance = self.__balance + interest

            print("Interest added successfully!")
            print("Interest amount: €", round(interest, 2))

            self.add_transaction(
                "Interest added €" + str(round(interest, 2))
            )

        else:
            print("Please enter a positive interest rate.")


my_account = BankAccount("Dhanveer", 1000, "10001")


while True:

    print("\n===== BANK MANAGEMENT SYSTEM =====")

    print("1. Deposit Money")
    print("2. Withdraw Money")
    print("3. Check Balance")
    print("4. Transaction History")
    print("5. Account Information")
    print("6. Add Interest")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        try:
            amount = float(input("Enter deposit amount: "))
            my_account.deposit(amount)

        except ValueError:
            print("Please enter a valid number.")

    elif choice == "2":

        try:
            amount = float(input("Enter withdrawal amount: "))
            my_account.withdraw(amount)

        except ValueError:
            print("Please enter a valid number.")

    elif choice == "3":

        my_account.display_balance()

    elif choice == "4":

        my_account.show_transaction_history()

    elif choice == "5":

        my_account.display_account_details()

    elif choice == "6":

        try:
            rate = float(input("Enter interest rate: "))
            my_account.add_interest(rate)

        except ValueError:
            print("Please enter a valid number.")

    elif choice == "7":

        print("Thank you for using our banking system!")
        break

    else:

        print("Invalid choice. Please select 1 to 7.")
