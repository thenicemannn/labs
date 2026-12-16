users = {
    "user1": {"password": "1111", "grades": [12, 10, 4, 8, 3]},
    "user2": {"password": "2222", "grades": [5, 7, 2, 11, 4]},
    "user3": {"password": "3333", "grades": [9, 12, 10, 6, 1]},
    "user4": {"password": "4444", "grades": [3, 4, 8, 5, 12]}
}

login = input("Введіть логін: ")
password = input("Введіть пароль: ")

if login in users and users[login]["password"] == password:
    grades = users[login]["grades"]

    good = 0
    bad = 0

    for grade in grades:
        if 5 <= grade <= 12:
            good += 1
        elif 1 <= grade <= 4:
            bad += 1

    print("Вхід успішний!")
    print("Ваші оцінки:", grades)
    print("Задовільних оцінок:", good)
    print("Незадовільних оцінок:", bad)

else:
    print("Неправильний логін або пароль!")
