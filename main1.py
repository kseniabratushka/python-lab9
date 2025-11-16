import csv
import os

try:
    csvfile = open("Lab9.csv", "r", encoding="utf-8")
    
    lines = csvfile.readlines()
    csvfile.seek(0)
    
    print("Вміст файлу Lab9.csv:")
    print("=" * 60)
    for line in lines:
        print(line.strip())
    print("=" * 60)
    
    print("\nРік: GDP per capita")
    data = []
    
    for line in lines[1:]:
        if line.strip():
            parts = line.strip().split(',')
            if len(parts) >= 7:
                try:
                    year = parts[4].replace('"', '')
                    value_str = parts[6].replace('"', '')
                    value = float(value_str)
                    print(f"{year}: {value}")
                    data.append((year, value))
                except ValueError:
                    continue
    
    csvfile.close()

    if data:
        min_year, min_value = min(data, key=lambda x: x[1])
        max_year, max_value = max(data, key=lambda x: x[1])
        
        print(f"\nРезультати пошуку:")
        print(f"Найнижче значення: {min_value} (рік {min_year})")
        print(f"Найвище значення: {max_value} (рік {max_year})")
        
        with open("result_lab9.csv", "w", newline='', encoding="utf-8") as result_file:
            writer = csv.writer(result_file)
            writer.writerow(["Тип", "Рік", "Значення GDP per capita"])
            writer.writerow(["Мінімум", min_year, min_value])
            writer.writerow(["Максимум", max_year, max_value])
        
        print("Результати записано у файл result_lab9.csv")

except Exception as e:
    print(f"Помилка при читанні файлу: {e}")