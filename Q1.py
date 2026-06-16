# Q1. Create a class BankAccount with: (4 Marks)
# • Private variable __balance = 10000
# • Method deposit(amount) fi add to balance and print new balance
# • Method withdraw(amount) fi if amount > balance print 'Insufficient!', else deduct
# • Method get_balance() fi print current balance
# Create 2 objects and perform deposit and withdraw operations on both.



class BankAccount:
    def __init__(self):
         self.__balance=1000
    def deposit(self, amount):
         self.__balance+=amount
         print("new balnce", self.__balance)
    def withdraw(self, amount):
         if amount > self.__balance:
              print("insufficient")
         else:
              print("deducted")
    def get_balance(self):
         print("Current balance", self.__balance)

acc1= BankAccount()
acc1.deposit(15000)
acc1.withdraw(900)
acc1.get_balance()

acc2= BankAccount()
acc2.deposit(2000)
acc2.withdraw(700)
acc2.get_balance()


