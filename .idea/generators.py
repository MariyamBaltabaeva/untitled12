# generators.py

def expense_only(budget):
    for amount, kind in budget.transactions:
        if kind == "expense":
            yield (amount, kind)


def expensive_expenses(expense_gen, threshold):
    for amount, kind in expense_gen:
        if amount > threshold:
            yield (amount, kind)