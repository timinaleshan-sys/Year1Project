class Expense:
    """ Class Expense defines expenses recorded in the system, Attributes: expense_id, 
    description, category, amount, Methods:update_amount, change_category,
    calculate_expense """

    def __init__(self, expense_id, description, category, amount):
        self.expense_id = expense_id
        self.description = description
        self.category = category
        self.amount = amount

    def update_amount(self, amount):
        self.amount = amount

    def change_category(self, category):
        self.category = category

    def calculate_expense(self):
        return self.amount

    def __str__(self):
        return f"Expense: {self.description}, Amount: €{self.amount}"