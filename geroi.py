# класс - шаблон; сам объекты не создаёт
class Hero:
    def __init__(self, name):
        self.name = name
        self.energy = 100

    def attack(self):
        # атака тратит энергию
        self.energy = self.energy - 10
        print(f"{self.name} атакует! Энергия: {self.energy}")

hero1 = Hero("Ария")
hero2 = Hero("Кай")
hero1.attack()
print(f"{hero1.name}: энергия {hero1.energy}")
print(f"{hero2.name}: энергия {hero2.energy}")

