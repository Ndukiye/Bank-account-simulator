import json
file_path = "bank_data.json"
# data = [{"name":"David", "balance":2000, "account_type": "savings" }]
try:
    with open(file_path,"r") as file:
        data = json.load(file)
except FileNotFoundError or None:
    with open(file_path, "w") as file:
        data = []

def get_accounts():
    with open(file_path, "r") as file:
        data = json.load(file)
    return data

def update_accounts(new_data):
    data.append(new_data)
    with open(file_path, "w") as file:
        json.dump(data,file,indent=4)

def update_new_balance(data):
    with open(file_path, "w") as file:
        json.dump(data,file,indent=4)
