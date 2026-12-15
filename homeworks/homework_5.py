class Contact:
    def __init__(self, name, phone_number):
        self.name = name
        self.phone_number = phone_number

    @staticmethod
    def validate_phone_number(phone_number):
        if len(phone_number) == 10:
            return True
        else:
            return False

class ContactList:
    all_contacts = []

    @classmethod
    def add_contact(cls, name, phone_number):
        if Contact.validate_phone_number(phone_number):
            contact1 = Contact(name, phone_number)
        else:
            raise ValueError("в номере не 10 цифр")
        cls.all_contacts.append(contact1)

print(ContactList.all_contacts)

ContactList.add_contact("Рапунцель", "0700189000")
ContactList.add_contact("Виктор", "0500123957")
ContactList.add_contact("Франческо", "0500993957")

for contact in ContactList.all_contacts:
    print(contact.name, contact.phone_number)

ContactList.add_contact("Жузель", "05001957")
