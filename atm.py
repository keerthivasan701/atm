class ATM:
    def __init__(self, balance=1000):
        self.balance = balance

    #1 usage
    def check_balance(self):
        return f"Your account balance is ${self.balance}"
    
    #1 usage
    def deposit(self, amount):
        self.balance += amount
        return f"Deposited ${amount}. Your new balance is ${self.balance}"
    
    #1 usage
    def withdraw(self, amount):
        if self.balance >= amount:
            self.balance -= amount
            return f"Withdraw ${amount}. Your new balance is ${self.balance}"
        else:
            return "Insufficint funds. Withdraw failed. z "
        
 # create an instance of the ATM
atm = ATM()
while True:
        print("1.check Balance")
        print("2. Deposit")
        print("3. withdraw")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            print(atm.check_balance())
        elif choice == '2':
            amount = float(input("Enter the deposit amount: "))
            print(atm.deposit(amount))
        elif choice == '3':
            amount = float(input("Enter the withdraw amount: "))
            print(atm.withdraw(amount))
        elif choice == '4':
            print("thank you for using the ATM. Goodbye!")
            break
        else:
            print("Invalid choice. please select a valid option.")
                 