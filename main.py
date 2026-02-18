from bank import Bank

bank = Bank()

acc1 = bank.create_account("John", 1000)

print(acc1.get_balance())
