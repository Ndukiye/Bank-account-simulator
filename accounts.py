class BankAccount:
    def __init__(self,name, balance):
        self.name = name
        self.balance = balance
        self.transaction_logs = []
    
    def __str__(self):
       return f'Account name: {self.name}, Balance: {self.balance}'
    
    def withdraw(self, withdrawal_amount):
        self.balance -= withdrawal_amount
        self.transaction_logs.append(f'{withdrawal_amount} withdrawal')
        print(f'{withdrawal_amount} withdrawal successful, your new balance is {self.balance}')

    def deposit(self, deposit_amount):
        self.balance += deposit_amount
        print(f'{deposit_amount} deposit succesful, new balance is {self.balance}')

    def transfer(self, transfer_amount, recipient):
        self.balance -= transfer_amount
        self.transaction_logs.append(f'{transfer_amount} transfer to {recipient}')
        print(f'{transfer_amount} transfer to {recipient} successful')
    
    def get_statement(self):
        for item in self.transaction_logs: print(item)
    
    
class SavingsAccount(BankAccount):
    min_balance = 100
    def apply_interest(self):
        interest_rate = 1000
        self.balance +=interest_rate
    
    def withdraw(self, withdrawal_amount):
        if self.check_min_balance(withdrawal_amount,"withdraw"): super().withdraw(withdrawal_amount)

    def transfer(self, transfer_amount, recipient):
        if self.check_min_balance(transfer_amount,"transfer"): super().transfer(transfer_amount, recipient)

    def check_min_balance(self,amount,type):
        if (self.balance - amount) > self.min_balance: 
            return True
        else:
            print(f'{amount} {type} failed, current savings balance = {self.balance}')

class CurrentAccount(BankAccount):
    overdraft = -50000

    def withdraw(self, withdrawal_amount):
        if (self.overdraft_limit_checker(withdrawal_amount,"withdrawal")): return super().withdraw(withdrawal_amount)
    
    def transfer(self, transfer_amount, recipient):
         if (self.overdraft_limit_checker(transfer_amount,"transfer")):return super().transfer(transfer_amount, recipient)
    
    def overdraft_limit_checker(self,amount,type):
        if (self.balance - amount) > self.overdraft: return True
        else: print(f'{amount} {type} exceeds overdraft limit, Current Balance = {self.balance}')
    

# ND_account = SavingsAccount("Ndukiye Orukaria",50000)
# print(ND_account)
# ND_account.withdraw(5000)
# ND_account.transfer(1000,"Amaebi Orukaria")
# ND_account.get_statement()
# print(ND_account)