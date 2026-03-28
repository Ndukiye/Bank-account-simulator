from storage import update_accounts,get_accounts,update_new_balance
from accounts import BankAccount,CurrentAccount,SavingsAccount

def create_account(name,balance,account_type):
    new_data = {"name":name,"balance":balance,"account_type":account_type}
    update_accounts(new_data)

def update_balance(acct_name,amnt):
    accounts = get_accounts()
    for acct in accounts:
        if acct["name"].lower() == acct_name.lower():
            acct["balance"] = amnt
            update_new_balance(accounts)
            break


def login(name):
    accounts = get_accounts()
    for account in accounts:
        if account["name"] == name:
            name = account["name"]
            balance = int(account["balance"])
            account_type = (account["account_type"])
            login_page(name,balance,account_type)
    print(f'user {name} not found')

def login_page(name,balance,account_type):
    print(f'\n Welcome {name}\n Balance: {balance}\n')
    check_account_type_savings = account_type.lower() == "savings"
    if check_account_type_savings: user_account = SavingsAccount(name,balance)
    else: user_account = CurrentAccount(name,balance)       
    while True:
        if check_account_type_savings: 
            user_input = input("Deposit - 1\nWithdraw - 2\nTransfer - 3\nStatement - 4\nApply interest - 5\nLogout - 6\n")
        else: 
            user_input= input("Deposit - 1\nWithdraw - 2\nTransfer - 3\nStatement - 4\nLogout - 5\n")
        match user_input:
            case "1":
                deposit_amnt = int(input("Enter deposit amount: "))
                user_account.deposit(deposit_amnt)
                # update_balance(name,user_account.balance)
            case "2":
                withdrawal_amnt = int(input("Enter withdrawal amount: "))
                user_account.withdraw(withdrawal_amnt)
                # update_balance(name,user_account.balance)
            case "3":
                transfer_amnt = int(input("Enter deposit amount: "))
                recipient = input("Enter deposit amount: ")
                user_account.transfer(transfer_amnt,recipient)
                # update_balance(name,user_account.balance)
            case "4":
                user_account.get_statement
            case "5":
                if check_account_type_savings:
                    user_account.apply_interest()
                else:
                    break
            case "6":
                break
        update_balance(name,user_account.balance)
                

while True:
    user_input = input("\nBanking System\nCreate account - 1\nLogin -2\nQuit - 3\n")
    match user_input:
        case "1":
            name = input("Enter Name: ")
            balance = input("Set opening balance: ")
            account_type = input("Savings or Current? : ")
            create_account(name,balance,account_type)
        case "2":
            name = input("Enter Name: ")
            login(name)
        case "3":
            break

