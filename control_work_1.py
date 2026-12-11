class Animal:
    def __init__(self, name, age):
        self.__name = name
        self.__age = age

    def get_name(self):
        return self.__name

    def get_age(self):
        return self.__age

    def set_age(self, new_age):
        self.__age = new_age

    def set_name(self, new_name):
        self.__name = new_name

    def make_sound(self, sound):
        print(f"Животное издает звук {sound}")

class Dog(Animal):
    def make_sound(self, sound):
        print(f"Собака издает звук {sound}")

class Cat(Animal):
    def make_sound(self, sound):
        print(f"Кот издает звук {sound}")

dog1 = Dog("Лайка", 5)
cat1 = Cat("Гарфильд", 7)
cat1.set_name("Том")
cat1.set_age(10)
dog1.set_name("Вольт")
dog1.set_age(2)

dog1.make_sound('"Гав-гав"')
cat1.make_sound('"Мяу-Мяу"')

print(f"Имя: {dog1.get_name()}, возраст: {dog1.get_age()} лет")
print(f"Имя: {cat1.get_name()}, возраст: {cat1.get_age()} лет")



