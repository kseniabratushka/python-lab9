import json

students = [
    {"last_name": "Іваненко", "first_name": "Петро", "middle_name": "Олексійович", "birth_year": 2008, "birth_month": 3, "birth_day": 15, "gender": "чол"},
    {"last_name": "Петренко", "first_name": "Марія", "middle_name": "Іванівна", "birth_year": 2007, "birth_month": 7, "birth_day": 22, "gender": "жін"},
    {"last_name": "Сидоренко", "first_name": "Олег", "middle_name": "Петрович", "birth_year": 2008, "birth_month": 3, "birth_day": 8, "gender": "чол"},
    {"last_name": "Коваленко", "first_name": "Анна", "middle_name": "Сергіївна", "birth_year": 2008, "birth_month": 12, "birth_day": 5, "gender": "жін"},
    {"last_name": "Мельник", "first_name": "Дмитро", "middle_name": "Васильович", "birth_year": 2007, "birth_month": 7, "birth_day": 30, "gender": "чол"},
    {"last_name": "Шевченко", "first_name": "Оксана", "middle_name": "Миколаївна", "birth_year": 2008, "birth_month": 1, "birth_day": 14, "gender": "жін"},
    {"last_name": "Бондар", "first_name": "Сергій", "middle_name": "Олегович", "birth_year": 2008, "birth_month": 3, "birth_day": 25, "gender": "чол"},
    {"last_name": "Ткаченко", "first_name": "Наталія", "middle_name": "Андріївна", "birth_year": 2007, "birth_month": 11, "birth_day": 18, "gender": "жін"},
    {"last_name": "Лисенко", "first_name": "Віктор", "middle_name": "Ігорович", "birth_year": 2008, "birth_month": 7, "birth_day": 3, "gender": "чол"},
    {"last_name": "Гриценко", "first_name": "Катерина", "middle_name": "Володимирівна", "birth_year": 2008, "birth_month": 3, "birth_day": 12, "gender": "жін"}
]

jsonData = json.dumps(students, ensure_ascii=False)
with open("students.json", "wt", encoding='utf-8') as file:
    file.write(jsonData)

while True:    
    print("Виберіть опцію:\n 1 - Додати учня\n 2 - Переглянути дані\n 3 - Знайти учнів з днем народження у вказаному місяці\n 4 - Вийти") 
    x = input("Ваш вибір: ") 
    x = int(x)
    
    if x == 1:
        with open("students.json", "rt", encoding='utf-8') as file:
            jsonData = file.read()
            students = json.loads(jsonData)
            
            print("Додавання нового учня:")
            last_name = input("Прізвище: ")
            first_name = input("Ім'я: ")
            middle_name = input("По батькові: ")
            birth_year = int(input("Рік народження: "))
            birth_month = int(input("Місяць народження (1-12): "))
            birth_day = int(input("День народження: "))
            gender = input("Стать (чол/жін): ")
            
            students.append({
                "last_name": last_name,
                "first_name": first_name, 
                "middle_name": middle_name,
                "birth_year": birth_year,
                "birth_month": birth_month,
                "birth_day": birth_day,
                "gender": gender
            })
            
            jsonData = json.dumps(students, ensure_ascii=False)
            
        with open("students.json", "wt", encoding='utf-8') as file:
            file.write(jsonData)
            print("Учня успішно додано!")
    
    if x == 2:
        with open("students.json", "rt", encoding='utf-8') as file:
            jsonData = file.read()
            students = json.loads(jsonData)
            print("\nСписок учнів:")
            for student in students:
                print(f"{student['last_name']} {student['first_name']} {student['middle_name']} - "
                      f"{student['birth_day']:02d}.{student['birth_month']:02d}.{student['birth_year']} - {student['gender']}")
            print()
    
    if x == 3:
        with open("students.json", "rt", encoding='utf-8') as file:
            jsonData = file.read()
            students = json.loads(jsonData)
            
            month = int(input('Введіть місяць для пошуку (1-12): '))
            
            result = [{key: value for key, value in student.items() if key in ['first_name', 'last_name', 'birth_month', 'birth_day']}
                     for student in students if student['birth_month'] == month]
            
            if result:
                print(f"\nУчні з днем народження у {month}-му місяці:")
                for student in result:
                    print(f"{student['first_name']} {student['last_name']} - {student['birth_day']:02d}.{student['birth_month']:02d}")
                
                with open("birthday_results.json", "wt", encoding='utf-8') as result_file:
                    result_data = {
                        "search_month": month,
                        "found_students": result
                    }
                    json.dump(result_data, result_file, ensure_ascii=False, indent=2)
                print("Результати збережено у файлі birthday_results.json")
            else:
                print(f"Учнів з днем народження у {month}-му місяці не знайдено.")
    
    if x == 4:
        quit(0)