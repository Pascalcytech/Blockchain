class Wallet:
    def __init__(self, user_id: str, balance: float = 0.0):
        self.user_id = user_id
        self.balance = balance

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Le montant doit être supérieur à zéro")
        self.balance += amount

    def withdraw(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Le montant doit être supérieur à zéro")
        if amount > self.balance:
            raise ValueError("Solde insuffisant")
        self.balance -= amount
