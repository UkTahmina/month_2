TRIP_COST = 20

class TransportCard:
    def __init__(self, owner, balance = 0):
        self.__owner = owner
        self.__balance = balance

    def get_owner(self):
        return self.__owner

    def get_balance(self):
        return self.__balance

    def add_money(self, amount):
        if amount <= 0:
            raise ValueError("Нельзя пополнить баланс")
        else:
            self.__balance += amount

    def pay_for_trip(self):
        if self.__balance < TRIP_COST:
            raise ValueError("Нельзя оплатить за поездку")
        else:
            self.__balance -= TRIP_COST

object1 = TransportCard("Питер Паркер")
object2 = TransportCard("Брюс Уэйн")

object1.add_money(70)

print(object1.get_owner())
print(object1.get_balance())

object1.pay_for_trip()
print(object1.get_balance())

print(object2.get_owner())

try:
    object2.pay_for_trip()
except ValueError as error:
    print(error)

try:
    object2.add_money(-50)
except ValueError as error:
    print(error)

print(f"Владелец: {object1.get_owner()}, баланс: {object1.get_balance()}")
print(f"Владелец: {object2.get_owner()}, баланс: {object2.get_balance()}")

