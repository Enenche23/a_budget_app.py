class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = []

    def deposit(self, amount, description=''):
        self.ledger.append({'amount': amount, 'description': description})

    def withdraw(self, amount, description=''):
        if not self.check_funds(amount):
            return False
        self.ledger.append({'amount': -amount, 'description': description})
        return True

    def get_balance(self):
        return sum(item['amount'] for item in self.ledger)

    def transfer(self, amount, category):
        if not self.check_funds(amount):
            return False
        self.withdraw(amount, f'Transfer to {category.name}')
        category.deposit(amount, f'Transfer from {self.name}')
        return True

    def check_funds(self, amount):
        return amount <= self.get_balance()

    def __str__(self):
        title = f'{self.name:*^30}\n'
        items = ''
        for item in self.ledger:
            desc = f"{item['description'][:23]:23}"
            amt = f"{item['amount']:>7.2f}"
            items += f'{desc}{amt}\n'
        total = f'Total: {self.get_balance():.2f}'
        return title + items + total


def create_spend_chart(categories):
    spent = []
    for category in categories:
        total_withdrawn = sum(-item['amount'] for item in category.ledger if item['amount'] < 0)
        spent.append(total_withdrawn)

    total_spent = sum(spent)
    percentages = [int((amount / total_spent) * 100) // 10 * 10 for amount in spent]

    chart = 'Percentage spent by category\n'
    for level in range(100, -1, -10):
        chart += f'{level:>3}| '
        for pct in percentages:
            chart += 'o  ' if pct >= level else '   '
        chart += '\n'

    chart += '    ' + '-' * (len(categories) * 3 + 1) + '\n'

    max_len = max(len(category.name) for category in categories)
    for i in range(max_len):
        line = '     '
        for category in categories:
            if i < len(category.name):
                line += category.name[i] + '  '
            else:
                line += '   '
        if i < max_len - 1:
            line += '\n'
        chart += line

    return chart