class Transaction:
    def __init__(self,account,Transaction_type):
        self.account = account
        self.Transaction_type = Transaction_type



class Account:
    def __init__(self,account_no,Holder_name,balance = 0):
        self.account_no = account_no
        self.Holder_name = Holder_name
        self.balance = balance
        self.Transactions  = []

    def deposit(self,amount):
        if(amount > 0):
            self.amount += amount
            self.Transactions.append(Transaction(amount,'deposit'))
            print(f"The account is credited with {amount} New balance is {self.balance}")
        else:
            print("Invalid Input Type")
    def withdraw(self,amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            self.Transactions.append(Transaction(amount,'withdrawl'))
            print(f"The account is debited with {amount} New balance is {self.balance}")
        else:
            print("Invalid Input Type")


    def Transaction_History(self):
        print("\nTransaction History :")
    for Transaction in self.Transactions:
        print(f"₹{Transaction.amount} {Transaction.Transaction_type}")

    def display_Balance(self):
        print(f"\n Current balance for accoubt{self.account_no} : {self.balance}")


class Bank: