class Person:
    def __init__(self, name, birth_date, profession):
        self.name = name
        self.birth_date = birth_date
        self.profession = profession

    def introduce(self):
        print(f"Привет, меня зовут {self.name}, я родился {self.birth_date}, "
              f"работаю {self.profession}")


class Classmate(Person):
    def __init__(self, name, birth_date, profession, group_name):
        super().__init__(name, birth_date, profession)
        self.group_name = group_name

    def introduce(self):
        print(f"Привет, меня зовут {self.name}, я одногруппник, "
              f"я родился {self.birth_date}, работаю {self.profession}, "
              f"моя группа {self.group_name}")


class Friend(Person):
    def __init__(self, name, birth_date, profession, hobby):
        super().__init__(name, birth_date, profession)
        self.hobby = hobby

    def introduce(self):
        print(f"Привет, меня зовут {self.name}, я друг, "
              f"я родился {self.birth_date}, работаю {self.profession}, "
              f"моё хобби {self.hobby}")


# Доп. задание 2
class BestFriend(Friend):
    def __init__(self, name, birth_date, profession, hobby, shared_memory):
        super().__init__(name, birth_date, profession, hobby)
        self.shared_memory = shared_memory

    def introduce(self):
        super().introduce()  # сначала родительский метод
        print(f"Наше общее воспоминание: {self.shared_memory}")


# Пункты 6 и 7: 2 Classmate и 2 Friend
classmate1 = Classmate("Бектур", "5.12.2000", "программистом", "ИС-21")
classmate2 = Classmate("Айда", "3.04.2001", "дизайнером", "ИС-21")
friend1 = Friend("Алмаз", "5.12.2000", "программистом", "футбол")
friend2 = Friend("Нурлан", "10.08.2000", "менеджером", "гитара")

classmate1.introduce()
classmate2.introduce()
friend1.introduce()
friend2.introduce()

# Доп. задание 1: разные объекты в одном списке
people = [
    Person("Иван", "1.01.2000", "врачом"),
    classmate1,
    friend1,
    BestFriend("Эмир", "7.07.2000", "учителем", "шахматы", "поход на Иссык-Куль"),
]

print("\n--- Все вместе ---")
for p in people:
    p.introduce()