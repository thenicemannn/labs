# Каталог товарів
products = [
    {"name": "Хліб", "price": 30.50, "stock": 10},
    {"name": "Молоко", "price": 45.00, "stock": 15},
    {"name": "Шоколад", "price": 65.50, "stock": 8},
    {"name": "Сік", "price": 55.00, "stock": 12},
    {"name": "Печиво", "price": 40.00, "stock": 20}
]

# Кошик
cart = []

# Лямбда-функції
format_price = lambda price: f"{price:.2f}грн"
total_price = lambda cart: sum(item["price"] for item in cart)

# Дані адміністратора
admin_login = "admin"
admin_password = "1234"

while True:
    print("\n=== МІНІМАГАЗИН ===")
    print("1. Переглянути каталог")
    print("2. Додати товар у кошик")
    print("3. Переглянути кошик")
    print("4. Видалити товар з кошика")
    print("5. Купити товари")
    print("6. Увійти як адміністратор")
    print("0. Вийти")

    choice = input("Виберіть дію: ")

    if choice == "1":
        print("\n=== КАТАЛОГ ===")
        for i, product in enumerate(products, 1):
            print(i, product["name"],
                  format_price(product["price"]))

    elif choice == "2":
        for i, product in enumerate(products, 1):
            print(i, product["name"],
                  format_price(product["price"]))

        number = input("Введіть номер товару: ")

        if number.isdigit() and 1 <= int(number) <= len(products):
            product = products[int(number) - 1]

            if product["stock"] > 0:
                cart.append(product)
                product["stock"] -= 1
                print("Товар додано до кошика!")
            else:
                print("Товар закінчився!")
        else:
            print("Неправильний номер!")

    elif choice == "3":
        if len(cart) == 0:
            print("Кошик порожній!")
        else:
            print("\n=== КОШИК ===")
            for i, product in enumerate(cart, 1):
                print(i, product["name"],
                      format_price(product["price"]))

            print("Загальна сума:",
                  format_price(total_price(cart)))

    elif choice == "4":
        if len(cart) == 0:
            print("Кошик порожній!")
        else:
            for i, product in enumerate(cart, 1):
                print(i, product["name"])

            number = input("Номер товару для видалення: ")

            if number.isdigit() and 1 <= int(number) <= len(cart):
                product = cart.pop(int(number) - 1)
                product["stock"] += 1
                print("Товар видалено!")
            else:
                print("Неправильний номер!")

    elif choice == "5":
        if len(cart) == 0:
            print("Кошик порожній!")
        else:
            print("До сплати:",
                  format_price(total_price(cart)))

            cart.clear()
            print("Дякуємо за покупку!")

    elif choice == "6":
        login = input("Введіть логін: ")
        password = input("Введіть пароль: ")

        if login == admin_login and password == admin_password:
            print("\n=== ЗАЛИШКИ ТОВАРІВ ===")

            for product in products:
                print(product["name"],
                      product["stock"], "шт.")
        else:
            print("Неправильний логін або пароль!")

    elif choice == "0":
        print("До побачення!")
        break

    else:
        print("Невідома команда!")
