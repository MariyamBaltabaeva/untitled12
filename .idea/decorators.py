# decorators.py

def log_transaction(func):
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)

        # smart logging (amount + category)
        if len(args) >= 3:
            amount = args[1]
            category = args[2]
            print(f"New transaction added: {amount} | {category}")
        else:
            print("New transaction added.")

        return result

    return wrapper