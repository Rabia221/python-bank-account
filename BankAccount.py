class BankAccount:
    def __init__(self, name, balance=0):
        self.name = name
        self.balance = balance
        
    def deposit(self, amount):
            self.balance += amount
            print(f'Deposited {amount}. Balance : { self.balance}')
                
    def withdraw(self, amount):
            if amount > self.balance:
                  print('Insufficient balance')
            else:
                self.balance -= amount
                print(f'Withdraw { amount}.  Balance: {self.balance}')
                
acc=BankAccount('Aliya', 1000)
acc.deposit(500)
acc.withdraw(300)
                    
