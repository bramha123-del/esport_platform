class Wallet:
    def __init__(self, balance=0):
        self.balance = balance

    def credit(self, amount, reason=""):
        self.balance += amount
