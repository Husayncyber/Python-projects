
print('== Welcome to the Bank Simulator ==')

class BankAccount:

    def __init__(self, name, balance):
        self.name = name

        if balance < 0:
            print("Invalid number")
            self.balance = 0
        else:
            self.balance = balance

        self.history = []

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            self.history.append(f"Deposited: {amount}")
            print("Deposit successful!")
        else:
            print("Invalid number")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid number")
        elif amount <= self.balance:
            self.balance -= amount
            self.history.append(f"Withdrawn: {amount}")
            print("Withdrawal successful!")
        else:
            print("Insufficient balance!")

    def new_balance(self, amount):
        if amount >= 0:
            self.balance = amount
            self.history.append(f"New balance set: {amount}")
            print("Your balance is successfully changed")
        else:
            print("Invalid number")

    def show_balance(self):
        print(f"{self.name}'s balance: {self.balance} dollars")


# Users list
users = []

# Current user
current_user = None


while True:

    print('\n== BANK MENU ==')
    print('1. Create a user')
    print('2. Deposit')
    print('3. Withdraw')
    print('4. New balance')
    print('5. Show the balance')
    print('6. Show the total users list')
    print('7. Switch the user')
    print('8. Show transaction history')
    print('9. Exit')

    c = input('Choose >>> ')

    if c == '1':

        name = input('Enter your name: ')

        try:
            balance = float(input("Enter your current balance: "))
        except ValueError:
            print("Please enter a valid number")
            continue

        if balance < 0:
            print("Invalid number")
            continue

        new_user = BankAccount(name, balance)
        users.append(new_user)

        current_user = new_user

        print("User successfully created!")
        print("Username:", new_user.name)
        print("Balance:", new_user.balance)

    elif c == '2':

        if current_user is None:
            print("Please create or switch to a user first")
            continue

        try:
            amount = float(input("Enter the amount you want to deposit: "))
        except ValueError:
            print("Please enter a valid number")
            continue

        current_user.deposit(amount)

    elif c == '3':

        if current_user is None:
            print("Please create or switch to a user first")
            continue

        try:
            amount = float(input("Enter the amount you want to withdraw: "))
        except ValueError:
            print("Please enter a valid number")
            continue

        current_user.withdraw(amount)

    elif c == '4':

        if current_user is None:
            print("Please create or switch to a user first")
            continue

        try:
            amount = float(input("Enter the new balance: "))
        except ValueError:
            print("Please enter a valid number")
            continue

        current_user.new_balance(amount)

    elif c == '5':

        if current_user is None:
            print("Please create or switch to a user first")
            continue

        current_user.show_balance()

    elif c == '6':

        print("\n== Total users ==")

        if len(users) == 0:
            print("No users found")
        else:
            for user in users:
                print(f"Name: {user.name} | Balance: {user.balance}")

    elif c == '7':

        name = input("Enter the username you want to switch to: ")

        found = False

        for user in users:
            if user.name == name:
                current_user = user
                found = True
                print("User successfully switched to", name)
                break

        if not found:
            print("User not found!")

    elif c == '8':

        if current_user is None:
            print("Please create or switch to a user first")
            continue

        print(f"\n== {current_user.name}'s Transaction History ==")

        if len(current_user.history) == 0:
            print("No transactions yet")
        else:
            for transaction in current_user.history:
                print(transaction)

    elif c == '9':

        print("Thank you for using Bank Simulator!")
        break

    else:
        print("Invalid choice. Please choose 1-9.")
