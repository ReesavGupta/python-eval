class InsufficeientBalance(Exception):
    def __init__(self, message = "Insufficient Funds") -> None:
        super().__init__(message)
class BankAccount:
    def __init__(self, name, balance = 0) -> None:
        self.name = name
        self.balance = 0  
    
    def deposit(self, amount):
        if amount > 0 :
            self.balance += amount
        else:
            raise ValueError("theeeee amountttt cannot be -ve")

    def withdraw(self,amount):
        if amount > self.balance:
            raise InsufficeientBalance()
        elif amount <= 0:
            return f"withdrawl amount must be positive"
        else:
            self.balance -= amount
            return f"withdrawn: {amount}"
        

if __name__ == "__main__":
    account = BankAccount("Reesav", 1000)