class Account:
    def __init__(self,id,name,balance):
        self.id = id
        self.name = name
        self.balance = balance
        self.transactions = [] 
        self.transactions.append("Account created with balance: {}".format(self.balance))
    def deposit(self,amount):
        if amount <=0:
            raise ValueError("Deposit amount must be positive.") 
        
        self.balance += amount 
        self.transactions.append("Deposit: {}".format(amount))
        
    def withdraw(self,amount):
        if amount<=0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount>self.balance:
            raise ValueError("Insufficient funds.")
        
        self.balance -= amount
        
            
        self.transactions.append("Withdrew: {}".format(amount))
        
        
        
    def get_balance(self):
        return self.balance
        
    def get_history(self):
        return self.transactions
    def to_dict(self): #converts the account object to a dictionary format for easy storage or transmission. 
        return {
            "id": self.id,
            "name": self.name,
            "balance": self.balance,
            "transactions": self.transactions
        }
    @classmethod
    def from_dict(cls, data):
        account = cls(data["id"], data["name"], data["balance"])
        account.transactions = data["transactions"]
        return account


        

