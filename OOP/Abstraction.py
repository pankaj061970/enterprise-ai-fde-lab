from abc import ABC, abstractmethod

class BeverageMachine(ABC):
    @abstractmethod
    def make_coffee(self):
        pass

    @abstractmethod
    def make_tea(self):
        pass


class coffeeMachine(BeverageMachine):
    def __init__(self,brand,water_level):
        self.brand = brand
        self.water_level = water_level

    def make_coffee(self):
        print(f"Hot cup coffee is ready from {self.brand}!")

    def make_tea(self):
        print(f"Hot cup masala tea is ready from {self.brand}!")

class SmartcoffeeMachine(coffeeMachine):
    def check_water(self):
        print("Water level is Okay, you can make coffee or tea!")


machine = coffeeMachine('Tata',100)
machine.make_coffee()
machine.make_tea()

machine2 = SmartcoffeeMachine('Philips',50)
machine2.make_coffee()
machine2.make_tea()
machine2.check_water()
   