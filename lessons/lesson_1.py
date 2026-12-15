class Car:
    # методы
    # initialize - конструктор, инициализатор
    def __init__(self, marka, color):
        # свойства объекта
        self.marka = marka
        self.color = color
        print(f'в конструкторе: {self}')

    def drive_to(self, destination):
        # self.model = 'X5'
        print(f'Машина марки {self.marka} едет в сторону {destination}')

if __name__ == "__main__":
    car1 = Car('BMW', 'black')
    car2 = Car('Audi', 'silver')
    print(car1, car2)
    car1.color = 'white'
    print(f'Car 1: {car1.color}, {car1.marka}')
    print(f'Car 2: {car2.color}, {car2.marka}')
    car2.hourse_power = 100 # нежелательно
    print(f'Car 2: {car2.hourse_power}, {car2.marka}')
    car1.drive_to('Токмок')
    # print(car1.color, car2.color, car1.marka, car2.marka)

    class Char:
        def __init__(self, energy, attack):
            self.energy = energy
            self.attack = attack
    char1 = Char('100', '5')

