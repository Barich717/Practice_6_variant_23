def main():
    rows = cols = 0
    arr = None

    while True:
        print("""
        Меню:
          1. Ввод размера массива
          2. Создание массива
          3. Просмотр созданного массива
          4. Выполнение функций
          5. Выход
        """)
        choice = input("Ваш выбор: ").strip()

        if choice == "1":
            arr = None
            print(f"Размер задан: {rows}x{cols}. Теперь создайте массив.")

        elif choice == "2":
            if rows == 0 or cols == 0:
                print("Сначала введите размер массива (пункт 1).")
                continue

            print("""
            Создание массива:
              1. Вручную
              2. Автоматически (случайные целые от 0 до 100)
              3. Назад
            """)
            sub = input("Ваш выбор: ").strip()

            if sub == "1":
                print("Массив создан:")

            elif sub == "2":
                print("Массив создан:")

            elif sub == "3":
                continue

            else:
                print("Нет такого пункта.")

        elif choice == "3":
            if arr is None:
                print("Массив ещё не создан.")

        elif choice == "4":
            if arr is None:
                print("Сначала создайте массив (пункт 2).")

        elif choice == "5":
            print("Выход.")
            break

        else:
            print("Нет такого пункта.")


if __name__ == "__main__":
    main()