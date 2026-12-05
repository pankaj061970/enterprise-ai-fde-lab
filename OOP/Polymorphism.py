class Wallet:
    def pay(self,amount):
        print(f"Payment of {amount} is done from wallet")

    def refund(self,amount):
        print(f"Refund of {amount} is done to wallet")

class CreditCard:
      def pay(self,amount):
            print(f"Payment of {amount} is done from Credit Card") 

      def refund(self,amount):
        print(f"Refund of {amount} is done to Credit Card")

class UPI:
      def pay(self,amount):
            print(f"Payment of {amount} is done from UPI")
            
      def refund(self,amount):
            print(f"Refund of {amount} is done to UPI")

# Polymorphism in action: One function handles all payment types
def make_payment(payment_method, amount):
    payment_method.pay(amount)

def refund_payment(payment_method, amount):
    payment_method.refund(amount)


make_payment(Wallet(), 100)
refund_payment(Wallet(), 50)
make_payment(CreditCard(), 200)
refund_payment(CreditCard(), 100)
make_payment(UPI(), 300)
refund_payment(UPI(), 150)