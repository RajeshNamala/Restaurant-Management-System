from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay(self, amount):
        pass

class CashPayment(Payment):
    def pay(self, amount):
        print(f"₹{amount} paid using Cash")

class UpiPayment(Payment):
    def pay(self, amount):
        print(f"₹{amount} paid using UPI")