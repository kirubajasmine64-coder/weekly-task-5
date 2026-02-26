
class Payment:
    def pay(self, amount):
        print("Processing payment")


class CreditCardPayment(Payment):
    def pay(self, amount):
        print("Paid", amount, "using Credit Card")


class UPIPayment(Payment):
    def pay(self, amount):
        print("Paid", amount, "using UPI")


class WalletPayment(Payment):
    def pay(self, amount):
        print("Paid", amount, "using Wallet")

p1 = CreditCardPayment()
p2 = UPIPayment()
p3 = WalletPayment()

p1.pay(1000)
p2.pay(2000)
p3.pay(500)