import json

# Данные JSON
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

# Загружаем данные из JSON
data = json.loads(json_data)

# Выводим информацию
for product in data["products"]:
    print(f"Название: {product['name']}")
    print(f"Цена: {product['price']}")
    print(f"Вес: {product['weight']}")
    
    if product["available"]:
        print("В наличии")
    else:
        print("Нет в наличии!")
    
    print()  # Пустая строка для разделенияimport json

# Данные JSON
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

# Загрука данных из JSON
data = json.loads(json_data)

# Вывод информацию
for product in data["products"]:
    print(f"Название: {product['name']}")
    print(f"Цена: {product['price']}")
    print(f"Вес: {product['weight']}")
    
    if product["available"]:
        print("В наличии")
    else:
        print("Нет в наличии!")
    
    print()  
