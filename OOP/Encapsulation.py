class Wallet:
    # 1. Setup: runs automatically when you create a Wallet
    def __init__(self, starting_money):
        self.__money = starting_money  # Two underscores = Locked inside the box

    # 2. Safe way to add money
    def add_money(self, amount):
        if amount > 0:
            self.__money = self.__money + amount
        else:
            print("You can only add a positive amount!")

    # 3. Check the balance
    def check_balance(self):
        return self.__money

    def spend_money(self, amount):
        if amount <= 0:
            print("Amount must be greater than zero!")
        elif amount <= self.__money:
            self.__money = self._money - amount
        else:
            print("You have insufficient balance please contact your bank!!!")

MyWallet = Wallet(1000)
MyWallet.add_money(100)
print("Current Balance:", MyWallet.check_balance())
print("Spending 2000 on biryani and drinks...")
MyWallet.spend_money(2000)
print("Remaining Balance:", MyWallet.check_balance())


#Encapsulation is the bundling of data (variables) and the methods (functions) that operate on that data into a single unit (a class), while restricting direct access to some of the object's internal data to protect it from accidental or unauthorized changes