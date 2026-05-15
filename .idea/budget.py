# budget.py

class Budget:
    def __init__(self):
        self.transactions = [(100, "income"), (50, "expense")]
        self.index = 0

    def add_transaction(self, amount, kind):
        self.transactions.append((amount, kind))

    # ITERATOR
    def __iter__(self):
        self.index = 0
        return self

    def __next__(self):
        if self.index < len(self.transactions):
            amount, kind = self.transactions[self.index]
            self.index += 1

            return {
                "amount": amount,
                "type": kind
            }
        else:
            raise StopIteration