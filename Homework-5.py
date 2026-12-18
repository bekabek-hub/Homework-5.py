class Contact:
    def __init__(self, name, phone_number):
        self.name = name
        self.phone_number = phone_number

    @staticmethod
    def validate_phone_number(phone_number):
        return phone_number.isdigit() and len(phone_number) == 10

    def __str__(self):
        return f"{self.name}: {self.phone_number}"


class ContactList:
    all_contacts = []

    @classmethod
    def add_contact(cls, name, phone_number):
        if not Contact.validate_phone_number(phone_number):
            raise ValueError(f"Неверный номер: {phone_number}. Нужно ровно 10 цифр.")
        contact = Contact(name, phone_number)
        cls.all_contacts.append(contact)
        return contact


# Пример использования
ContactList.add_contact("Бектемир", "0555514585")
ContactList.add_contact("Роза", "0703090678")
ContactList.add_contact("Равил", "0777504024")
try:
    ContactList.add_contact("Ошибка", "12345")
except ValueError as e:
    print(e)

for c in ContactList.all_contacts:
    print(c)