import json

# Исходные данные
json_data = '''
{
  "products": [
    {
      "name": "Шоколад",
      "price": 50,
      "available": true,
      "weight": 100
    },
    {
      "name": "Кофе",
      "price": 100,
      "available": false,
      "weight": 250
    },
    {
      "name": "Чай",
      "price": 70,
      "available": true,
      "weight": 50
    }
  ]
}
'''

# Загружаем данные
data = json.loads(json_data)

# Запрашиваем у пользователя новый продукт
print("\n=== Добавление нового продукта ===")
name = input("Введите название продукта: ")
price = int(input("Введите цену: "))
weight = int(input("Введите вес: "))
available = input("Есть в наличии (да/нет): ").lower() == "да"

# Добавляем в список
new_product = {
    "name": name,
    "price": price,
    "available": available,
    "weight": weight
}
data["products"].append(new_product)

# Сохраняем в файл
with open("products.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("\n=== Содержимое итогового файла ===")

# Читаем и выводим из файла
with open("products.json", "r", encoding="utf-8") as f:
    saved_data = json.load(f)

for product in saved_data["products"]:
    print(f"\nНазвание: {product['name']}")
    print(f"Цена: {product['price']}")
    print(f"Вес: {product['weight']}")
    
    if product["available"]:
        print("В наличии")
    else:
        print("Нет в наличии!")
