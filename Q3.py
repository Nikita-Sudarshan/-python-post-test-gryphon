# Q3. Create Abstract class Payment with: (3 Marks)
# • Abstract method pay()
# • Abstract method receipt()
# Create 2 child classes: GPay and CreditCard — implement both methods.
# Create objects and call all methods.

from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay(self):
        pass
    
    @abstractmethod
    def receipt(self):
        pass
class GPay(Payment):
    def pay(self):
        print("payment done")
    def receipt(self):
        print("receipt generated")


g= GPay()
g.pay()
g.pay()
g.receipt()
print()