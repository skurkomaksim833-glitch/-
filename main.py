from logic import compare_options, find_best_option, make_customers


def ask_float(prompt, minimum):
    """Спрашивает число, пока пользователь не введёт его правильно."""
    while True:
        text = input(prompt)

        # Запятую заменяем на точку, чтобы можно было ввести 3,5.
        text = text.replace(",", ".")

        try:
            value = float(text)
        except ValueError:
            print("Ошибка: нужно ввести число.")
            continue

        if value < minimum:
            print("Ошибка: число должно быть не меньше", minimum)
            continue

        return value


def ask_int(prompt, minimum, maximum):
    """Спрашивает целое число в заданных пределах."""
    while True:
        text = input(prompt)

        try:
            value = int(text)
        except ValueError:
            print("Ошибка: нужно ввести целое число.")
            continue

        if value < minimum:
            print("Ошибка: число должно быть не меньше", minimum)
            continue

        if value > maximum:
            print("Ошибка: число должно быть не больше", maximum)
            continue

        return value


def show_help():
    """Печатает краткое описание программы."""
    print()
    print("Программа сравнивает, сколько бариста выгодно поставить на смену.")
    print("Она случайно создаёт поток клиентов и считает очередь.")
    print("Затраты = зарплата бариста + потерянная прибыль от ушедших клиентов.")
    print("Меньшие затраты означают лучший вариант.")


def run_calculation():
    """Спрашивает параметры смены и показывает результаты."""
    print()
    print("Смена длится 2 часа (120 минут).")

    clients_per_hour = ask_float("Клиентов в час: ", 1.0)
    service_time = ask_float("Среднее время заказа, мин: ", 0.1)
    max_baristas = ask_int("Максимум бариста для сравнения (1-10): ", 1, 10)
    patience = ask_float("Сколько минут клиент готов ждать: ", 0.0)
    salary = ask_float("Зарплата бариста, руб/час: ", 0.0)
    profit = ask_float("Прибыль с одного заказа, руб: ", 0.0)

    # Клиенты создаются один раз, чтобы все варианты сравнивались честно.
    customers = make_customers(clients_per_hour, service_time)

    options = compare_options(
        customers,
        max_baristas,
        patience,
        salary,
        profit,
    )

    print()
    print("Результаты за смену:")

    for option in options:
        baristas = option[0]
        lost = option[1]
        average_wait = option[2]
        total = option[3]

        print(
            baristas, "бариста |",
            "ушло:", lost, "|",
            "среднее ожидание:", round(average_wait, 1), "мин |",
            "итого:", round(total), "руб.",
        )

    best = find_best_option(options)

    print()
    print("Лучший вариант:", best[0], "бариста.")
    print("Затраты за смену:", round(best[3]), "руб.")


def main():
    """Показывает меню и ждёт выбора пользователя."""
    while True:
        print()
        print("==========================================")
        print(" Сколько бариста нужно кофейне?")
        print("==========================================")
        print("1. Рассчитать смену")
        print("2. Как работает программа")
        print("3. Выход")

        choice = input("Выберите пункт: ")

        if choice == "1":
            run_calculation()
        elif choice == "2":
            show_help()
        elif choice == "3":
            print("До свидания!")
            break
        else:
            print("Ошибка: введите 1, 2 или 3.")


main()