class BankAccount:

    def __init__(self, account_holder, balance, account_number):
        self.account_holder = account_holder
        self.__balance = balance
        self.account_number = account_number

        # Store all transactions in a list
        self.transaction_history = []

        self.transaction_history.append(
            f"{self.get_time()} - Account opened with €{balance:.2f}"
        )

    def get_time(self):
        return datetime.now().strftime("%d-%m-%Y %H:%M:%S")
      
    def deposit(self, amount):

        if amount > 0:
            self.__balance += amount

            self.transaction_history.append(
                f"{self.get_time()} - Deposited: €{amount:.2f}"
            )

            print("Deposit successful!")

        else:
            print("Invalid amount. Enter a positive number.")

    # WITHDRAW MONEY
    def withdraw(self, amount):

        if amount > 0 and amount <= self.__balance:

            self.__balance -= amount

            self.transaction_history.append(
                f"{self.get_time()} - Withdrawn: €{amount:.2f}"
            )

            print("Withdrawal successful!")

        else:
            print("Invalid amount or insufficient balance.")

    # DISPLAY BALANCE
    def display_balance(self):

        print("\n----- ACCOUNT DETAILS -----")
        print("Account Holder:", self.account_holder)
        print("Current Balance: €", round(self.__balance, 2))

    # GET BALANCE
    def get_balance(self):
        return self.__balance

    # TRANSACTION HISTORY
    def show_transaction_history(self):

        print("\n===== TRANSACTION HISTORY =====")

        if len(self.transaction_history) == 0:
            print("No transactions available.")

        else:
            for transaction in self.transaction_history:
                print(transaction)

    # ACCOUNT INFORMATION
    def display_account_details(self):

        print("\n===== ACCOUNT INFORMATION =====")
        print("Account Holder:", self.account_holder)
        print("Account Number:", self.account_number)
        print("Current Balance: €", round(self.__balance, 2))
        print("Total Transactions:", len(self.transaction_history) - 1)

    # ADD INTEREST
    def add_interest(self, rate):

        if rate > 0:

            interest = self.__balance * rate / 100

            self.__balance += interest

            self.transaction_history.append(
                f"{self.get_time()} - Interest added: €{interest:.2f}"
            )

            print("Interest added successfully!")
            print("Interest amount: €", round(interest, 2))

        else:
            print("Invalid interest rate.")


# CREATE BANK ACCOUNT

my_account = BankAccount("Dhanveer", 1000, "10001")


# MAIN BANKING MENU

while True:

    print("\n===== BANK MANAGEMENT SYSTEM =====")

    print("1. Deposit Money")
    print("2. Withdraw Money")
    print("3. Check Balance")
    print("4. Transaction History")
    print("5. Account Information")
    print("6. Add Interest")
    print("7. Exit")

    choice = input("\nEnter your choice: ")

    # DEPOSIT OPTION
    if choice == "1":

        try:
            amount = float(input("Enter deposit amount: "))
            my_account.deposit(amount)

        except ValueError:
            print("Please enter a valid number.")

    # WITHDRAW OPTION
    elif choice == "2":

        try:
            amount = float(input("Enter withdrawal amount: "))
            my_account.withdraw(amount)

        except ValueError:
            print("Please enter a valid number.")

    # CHECK BALANCE
    elif choice == "3":

        my_account.display_balance()

    # TRANSACTION HISTORY
    elif choice == "4":

        my_account.show_transaction_history()

    # ACCOUNT INFORMATION
    elif choice == "5":

        my_account.display_account_details()

    # ADD INTEREST
    elif choice == "6":

        try:
            rate = float(input("Enter interest rate (%): "))
            my_account.add_interest(rate)

        except ValueError:
            print("Please enter a valid number.")

    # EXIT
    elif choice == "7":

        print("\nThank you for using our banking system!")
        print("Have a nice day!")

        break

    # INVALID CHOICE
    else:

        print("Invalid choice. Please select 1 to 7.")
