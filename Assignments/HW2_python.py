class User:
    def __init__(self, name, email):
        self.name = name 
        self.email = email
    def display_info(self):
        print("My name is ", self.name, "and my address is ", self.email)

class BankAccount:
    def __init__(self, owner, balance = 0):
        self.owner = owner  
        self.balance = balance
    
    def deposit(self, amount):
        self.balance+= amount
        print("deposit", self.balance)
    
    def withdraw(self, amount):
        if (self.balance >= amount):
            self.balance-= amount
            print("withdraw", self.balance)
        else:
            print("Error")
    def display(self):
        self.owner.display_info()
        
user1 = User("Alice", "alice@example.com")
account1 = BankAccount(user1, 500)
account1.withdraw(150) 
account1.deposit(200)
account1.display()

print("-----------------------------------")

user2 = User("Bob", "bob@example.com")
account2 = BankAccount(user2, 1000)
account2.withdraw(300) 
account2.deposit(50)
account2.display()

print("-----------------------------------")

user3 = User("Charlie", "charlie@example.com")
account3 = BankAccount(user3, 0)
account3.withdraw(100) 
account3.deposit(500)
account3.deposit(250)
account3.display()    