import pickle
from collections import UserDict
from datetime import datetime


class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)


class Name(Field):
    pass


class Phone(Field):
    def __init__(self, value):
        if len(value) != 10 or not value.isdigit():
            raise ValueError("Phone number must contain 10 digits")
        super().__init__(value)


class Birthday(Field):
    def __init__(self, value):
        try:
            datetime.strptime(value, "%d.%m.%Y")
            super().__init__(value)
        except ValueError:
            raise ValueError("Birthday format must be DD.MM.YYYY")


class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []
        self.birthday = None

    def add_phone(self, phone):
        self.phones.append(Phone(phone))

    def remove_phone(self, phone):
        for p in self.phones:
            if p.value == phone:
                self.phones.remove(p)

    def edit_phone(self, old_phone, new_phone):
        for p in self.phones:
            if p.value == old_phone:
                self.phones.remove(p)
                self.phones.append(Phone(new_phone))

    def find_phone(self, phone):
        for p in self.phones:
            if p.value == phone:
                return p

    def add_birthday(self, birthday):
        self.birthday = Birthday(birthday)

    def __str__(self):
        phones = "; ".join(p.value for p in self.phones)
        birthday = self.birthday.value if self.birthday else "Not set"
        return f"Contact name: {self.name.value}, phones: {phones}, birthday: {birthday}"


class AddressBook(UserDict):
    def add_record(self, record):
        self.data[record.name.value] = record

    def find(self, name):
        return self.data.get(name)

    def delete(self, name):
        if name in self.data:
            del self.data[name]


def save_data(book, filename="addressbook.pkl"):
    with open(filename, "wb") as file:
        pickle.dump(book, file)


def load_data(filename="addressbook.pkl"):
    try:
        with open(filename, "rb") as file:
            return pickle.load(file)
    except FileNotFoundError:
        return AddressBook()


def parse_input(user_input):
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args


def main():
    book = load_data()

    print("Welcome to the assistant bot!")

    while True:
        user_input = input("Enter command: ")
        command, *args = parse_input(user_input)

        try:
            if command == "add":
                name, phone = args
                record = book.find(name)

                if record is None:
                    record = Record(name)
                    book.add_record(record)

                record.add_phone(phone)
                print("Contact added.")

            elif command == "change":
                name, old_phone, new_phone = args
                record = book.find(name)

                if record:
                    record.edit_phone(old_phone, new_phone)
                    print("Contact updated.")
                else:
                    print("Contact not found.")

            elif command == "phone":
                name = args[0]
                record = book.find(name)

                if record:
                    print(record)
                else:
                    print("Contact not found.")

            elif command == "all":
                for record in book.data.values():
                    print(record)

            elif command == "add-birthday":
                name, birthday = args
                record = book.find(name)

                if record:
                    record.add_birthday(birthday)
                    print("Birthday added.")
                else:
                    print("Contact not found.")

            elif command in ["close", "exit"]:
                save_data(book)
                print("Address book saved. Good bye!")
                break

            else:
                print("Invalid command.")

        except ValueError as error:
            print(error)
        except Exception:
            print("Enter correct command.")


if __name__ == "__main__":
    main()