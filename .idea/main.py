# main.py

from budget import Budget
from decorators import log_transaction
from generators import expense_only, expensive_expenses
from regex_parser import FinanceLog


# DECORATOR TEST
class App:

    @log_transaction
    def add_transaction(self, amount, category):
        print("Function running...")


app = App()
app.add_transaction(200, "income")


# ITERATOR TEST
print("\nITERATOR TEST")
budget = Budget()

for item in budget:
    print(item)


# GENERATOR TEST
print("\nGENERATOR TEST")
gen = expense_only(budget)
filtered = expensive_expenses(gen, 30)

for item in filtered:
    print(item)


# REGEX TEST
print("\nREGEX TEST")
log = FinanceLog()

line = "2026-05-01 12:30 Income +200.00"
print(log.parse_line(line))