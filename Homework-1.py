class Person:
    def __init__(self, name, birth_date, occupation, higher_education):
        self.name = name
        self.birth_date = birth_date
        self.occupation = occupation
        self.higher_education = higher_education #true или false

    def introduce(self):
            if self.higher_education:
                education = "есть высший образование"
            else:
                education = "высшего образование нет"
            print(f"Меня зовут {self.name}, я родился {self.birth_date},"
                  f" по професии {self.occupation}, {education}.")

#создаем экземпляр
p1 = Person("Айбек","12.05.2005", "программист", True)
p2 = Person("Мария","03.09.1998","Дизайнер", False)
p3 = Person("Иван","21.05.1987","Преподователь", True)
p4 = Person("Адил","06.09.2007","Студент",  True)


# печатание атрибута
for p in(p1,p2,p3):
    print(p.name, p.birth_date, p.occupation, p.higher_education)

#вызываем метод introduce
p1.introduce()
p2.introduce()
p3.introduce()
p4.introduce()