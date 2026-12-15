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

class Classmate(Person):
    def __init__(self, name, birth_date, occupation, higher_education, group_name):
        super().__init__(name, birth_date, occupation, higher_education)
        self.group_name = group_name

    def introduce(self):
        if self.higher_education:
            return f'Меня зовут {self.name}, я родилась {self.birth_date}, по профессии я {self.occupation}, высшее образование есть, я из группы {self.group_name} и одноклассницы Софии'
        else:
            return f'Меня зовут {self.name}, я родилась {self.birth_date}, по профессии я {self.occupation}, высшего образования нет, я из группы {self.group_name} и одноклассницы Софии'


class Friends(Person):
    def __init__(self, name, birth_date, occupation, higher_education, hobby):
        super().__init__(name, birth_date, occupation, higher_education)
        self.hobby = hobby

    def introduce(self):
        if self.higher_education:
            return f'Меня зовут {self.name}, я подруга Софии, родилась {self.birth_date}, по профессии я {self.occupation}, высшее образование есть, мое хобби {self.hobby}'
        else:
            return f'Меня зовут {self.name}, я подруга Софии, родилась {self.birth_date}, по профессии я {self.occupation}, высшего образования нет, мое хобби {self.hobby}'

classmate1 = Classmate("Джулия", "7.09.2001", "медсестра", False, "12-18")
classmate2 = Classmate("Ева", "19.02.2001", "медсестра", False, "12-18")
friends1 = Friends("Мари", "1.05.2003", "тренер", False, "танцевать")
friends2 = Friends("Раяна", "27.03.2003", "повар", True, "петь")

print(classmate1.introduce())
print(classmate2.introduce())
print(friends1.introduce())
print(friends2.introduce())


person3 = Person("Мила", "4.08.2000", "биолог", True)
classmate3 = Classmate("Женя", "13.07.2001", "журналист", False, "12-18")
friends3 = Friends("Диана", "10.05.2002", "учительницы", True, "шить")

spisok = [person3, classmate3, friends3]
for personn in spisok:
    print(personn.introduce())


