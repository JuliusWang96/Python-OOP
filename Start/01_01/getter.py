class BankAccount:
    def __init__(self, account_number, account_holder, balance=0.0):
        self._account_number = account_number
        self._account_holder = account_holder
        self.balance = balance

    # Getter Method
    def get_account_number(self):
        return self._account_number

    def get_account_holder(self):
        return self._account_holder

    def get_balance(self):
        return self.balance

# Example usage
if __name__ == "__main__":
    my_account = BankAccount(account_number="123456789", account_holder="John Doe", balance=1000.0)
    print("Account Number:", my_account.get_account_number())
    print("Account Holder:", my_account.get_account_holder())
    print("Balance:", my_account.get_balance())