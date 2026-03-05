import pickle
from typing import List, Tuple, Any
from models import AddressBook, Record  # Імпортуємо ваші класи

# --- Функції для роботи з файлами ---

def save_data(book: AddressBook, filename: str = "addressbook.pkl") -> None:
    """Зберігає об'єкт AddressBook у файл за допомогою pickle."""
    with open(filename, "wb") as f:
        pickle.dump(book, f)

def load_data(filename: str = "addressbook.pkl") -> AddressBook:
    """Завантажує AddressBook з файлу або повертає новий об'єкт, якщо файлу немає."""
    try:
        with open(filename, "rb") as f:
            return pickle.load(f)
    except (FileNotFoundError, EOFError, pickle.UnpicklingError):
        # Повертаємо нову книгу, якщо файл відсутній або пошкоджений
        return AddressBook()

# --- Ваші існуючі handlers (add_contact, birthdays тощо) з минулого ДЗ ---
# ... (залишаємо без змін, з анотаціями типів)

def parse_input(user_input: str) -> Tuple[str, List[str]]:
    if not user_input.strip():
        return "", []
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, args

# --- Основна функція ---

def main() -> None:
    # 1. Завантажуємо дані при старті
    book = load_data()
    print("Welcome to the assistant bot!")
    
    while True:
        user_input = input("Enter a command: ")
        command, args = parse_input(user_input)

        if command in ["close", "exit"]:
            # 2. Зберігаємо дані ПЕРЕД виходом
            save_data(book)
            print("Good bye!")
            break

        elif command == "hello":
            print("How can I help you?")

        # ... (обробка решти команд: add, phone, birthdays тощо)

        else:
            print("Invalid command.")

if __name__ == "__main__":
    main()
