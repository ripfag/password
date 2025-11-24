def pass_check():
    password = "Trump"
    while True:
        password_input = input("Введите пароль: ")
        if password_input == password:
            print("Пароль верный!")
            break
        else:
            print("Пароль неверный!")
            continue

pass_check()
