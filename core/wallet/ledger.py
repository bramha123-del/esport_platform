class Wallet:
    def __init__(self, balance=0):
        self.balance = balance
        self.ledger = []

    def credit(self, amount, reason):
        self.balance += amount
        self.ledger.append(("CREDIT", amount, reason))

    def debit(self, amount, reason):
        if amount > self.balance:
            raise Exception("Insufficient Balance")
        self.balance -= amount
        self.ledger.append(("DEBIT", amount, reason))
