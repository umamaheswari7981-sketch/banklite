import json
from account import Account


class Bank:
    def __init__(self):
        self.accounts=[]
        self.next_id = 1
    def create_account(self,name,balance):
        account = Account(self.next_id,name,balance) # composition:One class contains objects of another class.
        self.accounts.append(account) # composition: You are storing an object inside another object.
        self.next_id += 1
        return account
    def find_account_by_id(self,acc_id):
        for account in self.accounts:
            if account.id == acc_id:
                return account
        raise ValueError("Account with id {} not found.".format(acc_id)) 
    def deposit_to_account(self,acc_id,amount):
        account =self.find_account_by_id(acc_id)
        account.deposit(amount) 
       
    def withdraw_from_account(self,acc_id,amount):
        account = self.find_account_by_id(acc_id)
        account.withdraw(amount)
    def show_account_details(self, acc_id):
        account = self.find_account_by_id(acc_id)
        balance = account.get_balance()
        history = account.get_history()

        print("Account ID:", account.id)
        print("Name:", account.name)
        print("Balance:", balance)

        print("Transaction History:")
        for transaction in history:
            print(transaction)
    import json

    def save_to_file(self, filename):
        data = []
        for account in self.accounts:
            data.append(account.to_dict())
        with open(filename, "w") as file:
            json.dump(data, file) 
    def load_from_file(self, filename):
        with open(filename, "r") as file:
            data = json.load(file)
        self.accounts = []
        for account_data in data:
            account = Account.from_dict(account_data)
            self.accounts.append(account)
        if self.accounts:
            self.next_id = max(account.id for account in self.accounts) + 1



        