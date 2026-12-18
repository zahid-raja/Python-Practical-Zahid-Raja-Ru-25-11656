"""
Student Name : Zahid Raja
ERP Number   : RU-25-11656
Unit         : Unit 3
Question     : Q3.1 – Multi-Account Banking Application
"""


class BankAccount:
    """Base class representing a generic bank account."""

    def __init__(self, account_no: str, holder_name: str, balance: float = 0.0):
        self.account_no = account_no
        self.holder_name = holder_name
        self._balance = balance
        self.transactions = []

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self._balance += amount
        self.transactions.append(f"DEPOSIT: +Rs.{amount:.2f}")
        print(f"[{self.account_no}] Deposited Rs.{amount:.2f} | Balance: Rs.{self._balance:.2f}")

    def withdraw(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount > self._balance:
            print(f"[{self.account_no}] Insufficient funds for Rs.{amount:.2f}.")
            return
        self._balance -= amount
        self.transactions.append(f"WITHDRAW: -Rs.{amount:.2f}")
        print(f"[{self.account_no}] Withdrew Rs.{amount:.2f} | Balance: Rs.{self._balance:.2f}")

    def get_balance(self) -> float:
        return self._balance


class SavingsAccount(BankAccount):
    """Savings account with interest rate."""

    def __init__(self, account_no: str, holder_name: str, balance: float = 0.0, interest_rate: float = 0.04):
        super().__init__(account_no, holder_name, balance)
        self.interest_rate = interest_rate

    def add_interest(self) -> None:
        interest = self._balance * self.interest_rate
        self.deposit(interest)
        print(f"[{self.account_no}] Interest added at {self.interest_rate * 100:.1f}%")


class CurrentAccount(BankAccount):
    """Current account with overdraft limit."""

    def __init__(self, account_no: str, holder_name: str, balance: float = 0.0, overdraft_limit: float = 5000.0):
        super().__init__(account_no, holder_name, balance)
        self.overdraft_limit = overdraft_limit

    def withdraw(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount > self._balance + self.overdraft_limit:
            print(f"[{self.account_no}] Exceeds overdraft limit of Rs.{self.overdraft_limit:.2f}.")
            return
        self._balance -= amount
        self.transactions.append(f"WITHDRAW: -Rs.{amount:.2f}")
        print(f"[{self.account_no}] Withdrew Rs.{amount:.2f} | Balance: Rs.{self._balance:.2f}")


if __name__ == "__main__":
    print("=== MULTI-ACCOUNT BANKING APPLICATION ===")
    savings = SavingsAccount("SAV-1001", "Zahid Raja", 10000.0)
    current = CurrentAccount("CUR-2001", "Zahid Enterprises", 3000.0, overdraft_limit=5000.0)

    savings.deposit(2500.0)
    savings.add_interest()
    savings.withdraw(4000.0)

    print()
    current.withdraw(6000.0)  # Uses overdraft
    current.withdraw(3000.0)  # Exceeds overdraft limit
