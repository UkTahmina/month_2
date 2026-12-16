class Animal:
    def move(self):
        print("животное двигается")

class Flying(Animal):
    def move(self):
        print("умею летать")
        super().move()

class Swimming(Animal):
    def move(self):
        print("умею плавать")
        super().move()

class Duck(Flying, Swimming):
    def move(self):
        print("утка летает и плавает")
        super().move()

donald = Duck()
donald.move()
# MRO - method resolution order - порядок поиск метода
print(Duck.__mro__)
print(Duck.mro())
fish = Swimming()
fish.move()
print(Swimming.mro())
