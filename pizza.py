# данные вразброс:
# pizza1 = 'Маргарита'; address1 = 'Ленина 5'; status1 = 'готовится'
# pizza2 = 'Пепперони'; address2 = 'Мира 12'; status2 = 'готовится'

class Order:
    def __init__(self, pizza, address):
        self.pizza = pizza
        self.address = address
        self.status = 'готовится'

    def mark_ready(self):
        self.status = 'готов'

    def how_to_receive(self):
        return 'Способ получения уточняйте'


order1 = Order('Маргарита', 'Ленина 5')
order2 = Order('Пепперони', 'Мира 12')
order1.mark_ready()  # готов только первый!
print(order1.status)  # готов
print(order2.status)  # готовится

# продолжение: класс Order — на прошлом слайде
class DeliveryOrder(Order):
    def __init__(self, pizza, address, courier):
        super().__init__(pizza, address)
        self.courier = courier

    def how_to_receive(self):
        return f'Курьер {self.courier} везёт заказ'

class PickupOrder(Order):
    def how_to_receive(self):
        return 'Заберите заказ в пиццерии'

orders = [
    DeliveryOrder('Маргарита', 'Ленина 5', 'Айбек'),
    PickupOrder('Пепперони', 'Мира 12'),
]

for order in orders:
    print(order.how_to_receive())
# Курьер Айбек везёт заказ
# Заберите заказ в пиццерии