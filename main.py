class Category:
    def __init__(self, name, ledger):
        self.name = name
        self.ledger = []

    def deposit(self, amount, description = ''):
        self.ledger.append({'amount': amount, 'description': description})
    

    def withdraw(self, amount, description = ''):
        if not self.check_funds(amount):
            return False
        self.ledger.append({'amount': -amount, 'description': description})
        return True 
        

    def get_balance(self):
        return sum(item[amount] for item in self.ledger)

    def transfer(self, amount, category):
        if not self.check_funds(amount):
            return False
        self.ledger.withdraw(amount, f'Transfer to {category.name}')
        category.deposit(amount, f"Transfer from {self.name}")
        return True
        

    def check_funds(self, amount, balance):
        if self.amount > self.get_balance:
            return False
        return True

def create_spend_chart(categories):
    pass