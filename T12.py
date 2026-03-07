import pickle
from typing import List, Tuple, Any
from models import AddressBook, Record


def save_data(book: AddressBook, filename: str = "addressbook.pkl") -> None:
    """Зберігає об'єкт AddressBook у файл за допомогою pickle."""
    with open(filename, "wb") as f:
        pickle.dump(book, f)


def load_data(filename: str = "addressbook.pkl") -> AddressBook:
    """Завантажує AddressBook з файлу або повертає новий об'єкт."""
    try:
        with open(filename, "rb") as f:
            return pickle.load(f)
    except (FileNotFoundError, EOFError, pickle.UnpicklingError):
        return AddressBook()


def parse_input(user_input: str) -> Tuple[str, List[str]]:
    if not user_input.strip():
        return "", []
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, args


def main() -> None:
    book = load_data()
    print("Welcome to the assistant bot!")

    while True:
        user_input = input("Enter a command: ")
        command, args = parse_input(user_input)

        if command in ["close", "exit"]:
            save_data(book)
            print("Good bye!")
            break

        elif command == "hello":
            print("How can I help you?")

        # Тут мають бути ваші інші обробники (add, change, phone тощо)
        # Наприклад:
        # elif command == "add":
        #     print(add_contact(args, book))

        elif not command:
            continue

        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()
