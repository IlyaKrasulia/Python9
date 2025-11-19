import csv
import os

# --- КРОК 0: Створення тестового файлу (щоб код працював одразу) ---
# Це імітація завантаженого файлу з World Bank
input_filename = "GDP_Ukraine.csv"
output_filename = "GDP_Result.csv"

def create_dummy_file():
    data = [
        ["Year", "GDP per capita (US$)"],
        ["1991", "1489.7"], ["1992", "1370.8"], ["1993", "1246.3"], ["1994", "1027.2"],
        ["1995", "928.4"],  ["1996", "872.7"],  ["1997", "991.2"],  ["1998", "835.1"],
        ["1999", "635.8"],  ["2000", "635.7"],  ["2001", "780.7"],  ["2002", "879.5"],
        ["2003", "1048.5"], ["2004", "1367.2"], ["2005", "1828.7"], ["2006", "2303.0"],
        ["2007", "3068.6"], ["2008", "3891.0"], ["2009", "2543.1"], ["2010", "2965.1"],
        ["2011", "3569.7"], ["2012", "3855.4"], ["2013", "4029.7"], ["2014", "3104.6"],
        ["2015", "2124.6"], ["2016", "2187.7"], ["2017", "2640.3"], ["2018", "3095.1"],
        ["2019", "3659.0"]
    ]
    try:
        with open(input_filename, "w", newline='', encoding='utf-8') as f:
            writer = csv.writer(f, delimiter=';')
            writer.writerows(data)
        print(f"Файл {input_filename} успішно створено для тесту.")
    except Exception as e:
        print(f"Помилка створення файлу: {e}")

# Викликаємо функцію створення файлу
create_dummy_file()


# --- ОСНОВНА ПРОГРАМА ---
print("\n--- Початок обробки ---")

gdp_data = [] # Список для збереження даних у пам'яті

# 1. ЧИТАННЯ ФАЙЛУ
try:
    with open(input_filename, "r", encoding='utf-8') as csvfile:
        # Використовуємо DictReader, щоб звертатися за назвами колонок
        reader = csv.DictReader(csvfile, delimiter=';')
        
        print(f"{'Рік':<10} | {'ВВП на душу ($)':<15}")
        print("-" * 30)
        
        for row in reader:
            year = row["Year"]
            gdp_str = row["GDP per capita (US$)"]
            
            print(f"{year:<10} | {gdp_str:<15}")
            
            # Зберігаємо дані у список, перетворивши ВВП у число (float)
            gdp_data.append({
                "Year": year,
                "GDP": float(gdp_str)
            })
            
except FileNotFoundError:
    print(f"Помилка: Файл {input_filename} не знайдено!")
except Exception as e:
    print(f"Виникла помилка при читанні: {e}")


# 2. ПОШУК МІНІМУМУ ТА МАКСИМУМУ
if gdp_data:
    # Знаходимо запис з максимальним ВВП
    max_entry = max(gdp_data, key=lambda x: x['GDP'])
    # Знаходимо запис з мінімальним ВВП
    min_entry = min(gdp_data, key=lambda x: x['GDP'])

    print("\n--- Результати пошуку ---")
    print(f"Найвищий ВВП: {max_entry['GDP']}$ у {max_entry['Year']} році")
    print(f"Найнижчий ВВП: {min_entry['GDP']}$ у {min_entry['Year']} році")

    # 3. ЗАПИС РЕЗУЛЬТАТУ В НОВИЙ ФАЙЛ
    try:
        with open(output_filename, "w", newline='', encoding='utf-8') as outfile:
            fieldnames = ["Statistic", "Year", "GDP Value"]
            writer = csv.DictWriter(outfile, fieldnames=fieldnames, delimiter=';')
            
            writer.writeheader()
            writer.writerow({
                "Statistic": "Max GDP",
                "Year": max_entry['Year'],
                "GDP Value": max_entry['GDP']
            })
            writer.writerow({
                "Statistic": "Min GDP",
                "Year": min_entry['Year'],
                "GDP Value": min_entry['GDP']
            })
            
        print(f"\nРезультати успішно збережено у файл {output_filename}")
        
    except Exception as e:
        print(f"Помилка при запису файлу: {e}")
else:
    print("Дані не було завантажено, розрахунок неможливий.")