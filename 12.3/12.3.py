import json

# Создаём файл en-ru.txt с исходными данными
en_ru_content = """cat - кошка
dog - собака
home - домашняя папка, дом
mouse - мышь, манипулятор мышь
to do - делать, изготавливать
to make - изготавливать
"""

with open("en-ru.txt", "w", encoding="utf-8") as f:
    f.write(en_ru_content)

# Строим русско-английский словарь
ru_en = {}

with open("en-ru.txt", "r", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        
        # Разделяем английскую и русскую части
        eng_part, ru_part = line.split(" - ")
        eng_word = eng_part.strip()
        
        # Разбиваем русские варианты (через запятую)
        ru_variants = [v.strip() for v in ru_part.split(",")]
        
        # Добавляем в словарь
        for ru_v in ru_variants:
            if ru_v not in ru_en:
                ru_en[ru_v] = []
            if eng_word not in ru_en[ru_v]:
                ru_en[ru_v].append(eng_word)

# Сортируем по алфавиту (по русским словам)
sorted_ru_en = sorted(ru_en.items())

# Записываем в файл ru-en.txt
with open("ru-en.txt", "w", encoding="utf-8") as f:
    for ru_word, eng_list in sorted_ru_en:
        eng_list_sorted = sorted(eng_list)
        f.write(f"{ru_word} - {', '.join(eng_list_sorted)}\n")

print("Готово! Создан файл ru-en.txt")

# Показываем содержимое
print("\n=== Содержимое ru-en.txt ===")
with open("ru-en.txt", "r", encoding="utf-8") as f:
    print(f.read())
