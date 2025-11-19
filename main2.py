import json
import os

# Назва файлу для зберігання бази даних
FILE_NAME = "students_data.json"
# Назва файлу для збереження результатів пошуку (завдання варіанту)
RESULT_FILE = "search_results.json"

# Початкові дані (якщо файл не існує)
initial_data = [
    {"Surname": "Шевченко", "Name": "Тарас", "Patronymic": "Григорович", "BirthDate": {"Year": 2005, "Month": 3, "Day": 9}, "Gender": "Ч"},
    {"Surname": "Українка", "Name": "Леся", "Patronymic": "Петрівна", "BirthDate": {"Year": 2006, "Month": 2, "Day": 25}, "Gender": "Ж"},
    {"Surname": "Франко", "Name": "Іван", "Patronymic": "Якович", "BirthDate": {"Year": 2005, "Month": 8, "Day": 27}, "Gender": "Ч"},
    {"Surname": "Костенко", "Name": "Ліна", "Patronymic": "Василівна", "BirthDate": {"Year": 2005, "Month": 3, "Day": 19}, "Gender": "Ж"},
    {"Surname": "Стус", "Name": "Василь", "Patronymic": "Семенович", "BirthDate": {"Year": 2004, "Month": 1, "Day": 6}, "Gender": "Ч"},
    {"Surname": "Симоненко", "Name": "Василь", "Patronymic": "Андрійович", "BirthDate": {"Year": 2005, "Month": 1, "Day": 8}, "Gender": "Ч"},
    {"Surname": "Тичина", "Name": "Павло", "Patronymic": "Григорович", "BirthDate": {"Year": 2004, "Month": 1, "Day": 23}, "Gender": "Ч"},
    {"Surname": "Рильський", "Name": "Максим", "Patronymic": "Тадейович", "BirthDate": {"Year": 2005, "Month": 3, "Day": 19}, "Gender": "Ч"},
    {"Surname": "Гончар", "Name": "Олесь", "Patronymic": "Терентійович", "BirthDate": {"Year": 2004, "Month": 4, "Day": 3}, "Gender": "Ч"},
    {"Surname": "Забужко", "Name": "Оксана", "Patronymic": "Стефанівна", "BirthDate": {"Year": 2006, "Month": 9, "Day": 19}, "Gender": "Ж"}
]

# --- 1. Функції роботи з файлами ---
def load_data():
    """Завантажує дані з JSON файлу або створює його з початковими даними."""
    if not os.path.exists(FILE_NAME):
        save_data(initial_data)
        return initial_data
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, IOError):
        return []

def save_data(data):
    """Зберігає список студентів у JSON файл."""
    try:
        with open(FILE_NAME, "w", encoding="utf-8") as file:
            # ensure_ascii=False дозволяє коректно зберігати кирилицю
            json.dump(data, file, indent=4, ensure_ascii=False)
        print("Дані успішно збережено.")
    except IOError as e:
        print(f"Помилка збереження: {e}")

def save_results(data):
    """Зберігає результат пошуку в окремий файл."""
    try:
        with open(RESULT_FILE, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4, ensure_ascii=False)
        print(f"Результат записано у файл {RESULT_FILE}")
    except IOError as e:
        print(f"Помилка запису результатів: {e}")

# --- 2. Функції інтерфейсу ---
def print_students(data):
    """Виводить вміст JSON на екран."""
    if not data:
        print("Список порожній.")
        return
    print(f"\n{'ID':<3} | {'Прізвище':<15} | {'Ім\'я':<10} | {'Стать':<5} | {'Дата нар.':<10}")
    print("-" * 55)
    for idx, s in enumerate(data):
        dob = f"{s['BirthDate']['Day']:02}.{s['BirthDate']['Month']:02}.{s['BirthDate']['Year']}"
        print(f"{idx+1:<3} | {s['Surname']:<15} | {s['Name']:<10} | {s['Gender']:<5} | {dob:<10}")

def add_student(data):
    """Додає нового студента."""
    print("\n--- Додавання запису ---")
    surname = input("Прізвище: ")
    name = input("Ім'я: ")
    patronymic = input("По батькові: ")
    gender = input("Стать (Ч/Ж): ")
    try:
        year = int(input("Рік народження: "))
        month = int(input("Місяць народження (1-12): "))
        day = int(input("День народження: "))
        
        new_record = {
            "Surname": surname,
            "Name": name,
            "Patronymic": patronymic,
            "BirthDate": {"Year": year, "Month": month, "Day": day},
            "Gender": gender
        }
        data.append(new_record)
        save_data(data)
    except ValueError:
        print("Помилка! Дата має бути числом.")

def delete_student(data):
    """Видаляє студента за номером у списку."""
    print_students(data)
    try:
        idx = int(input("\nВведіть номер (ID) учня для видалення: ")) - 1
        if 0 <= idx < len(data):
            removed = data.pop(idx)
            save_data(data)
            print(f"Видалено: {removed['Surname']} {removed['Name']}")
        else:
            print("Невірний номер.")
    except ValueError:
        print("Введіть коректне число.")

def search_by_surname(data):
    """Пошук за прізвищем."""
    query = input("\nВведіть прізвище для пошуку: ").lower()
    found = [s for s in data if query in s['Surname'].lower()]
    if found:
        print("\nЗнайдено:")
        print_students(found)
    else:
        print("Нічого не знайдено.")

# --- 3. ІНДИВІДУАЛЬНЕ ЗАВДАННЯ ---
def find_by_birth_month(data):
    """
    Визначає, чи є учні, у яких день народження у вказаний місяць.
    Виводить ім'я та прізвище, зберігає результат у окремий JSON.
    """
    print("\n--- Пошук іменинників за місяцем ---")
    try:
        month_query = int(input("Введіть номер місяця (1-12): "))
        
        # Генератор списку (List Comprehension) для фільтрації
        results = [
            s for s in data 
            if s['BirthDate']['Month'] == month_query
        ]
        
        if results:
            print(f"\nЗнайдено учнів, що народилися у {month_query}-му місяці:")
            for s in results:
                print(f" -> {s['Surname']} {s['Name']}")
            
            # Запис у файл результатів
            save_results(results)
        else:
            print("У цьому місяці ніхто не народився.")
            # Записуємо порожній список або повідомлення, за бажанням
            save_results([])
            
    except ValueError:
        print("Будь ласка, введіть число.")

# --- 4. Головне меню ---
def main():
    students = load_data()
    
    while True:
        print("\n" + "="*30)
        print(" МЕНЮ РОБОТИ З JSON")
        print("="*30)
        print("1. Показати всі записи")
        print("2. Додати запис")
        print("3. Видалити запис")
        print("4. Пошук за прізвищем")
        print("5. Знайти учнів за місяцем народження (Варіант)")
        print("0. Вихід")
        
        choice = input("Оберіть дію: ")
        
        if choice == "1":
            print_students(students)
        elif choice == "2":
            add_student(students)
        elif choice == "3":
            delete_student(students)
        elif choice == "4":
            search_by_surname(students)
        elif choice == "5":
            find_by_birth_month(students)
        elif choice == "0":
            print("Робота завершена.")
            break
        else:
            print("Невірний вибір. Спробуйте ще раз.")

if __name__ == "__main__":
    main()