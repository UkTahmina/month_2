class Person:
    def __init__(self, name, birth_date, occupation, higher_education):
        self.name = name
        self.birth_date = birth_date
        self.occupation = occupation
        self.higher_education = higher_education
    def introduce(self):
        if self.higher_education:
            return f'Меня зовут {self.name}, я родилась {self.birth_date}, по профессии я {self.occupation}, высшее образование есть'
        else:
            return f'Меня зовут {self.name}, я родилась {self.birth_date}, по профессии я {self.occupation}, высшего образования нет'


person1 = Person("Дженни", "28 ноября", "доктор", True)
person2 = Person("Мари", "30 марта", "юрист", False)
print(f'Имя: {person1.name}, дата рождения: {person1.birth_date}, профессия: {person1.occupation}, высшее образование: {person1.higher_education}')
print(f'Имя: {person2.name}, дата рождения: {person2.birth_date}, профессия: {person2.occupation}, высшее образование: {person2.higher_education}')
print(person1.introduce())
print(person2.introduce())




