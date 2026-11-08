import numpy as np
from collections import Counter

# ---------- ВСПОМОГАТЕЛЬНЫЕ ФУНКЦИИ ----------

def input_size():
    while True:
        try:
            rows = int(input("Введите количество строк (высота): "))
            cols = int(input("Введите количество столбцов (ширина): "))
            if rows > 0 and cols > 0:
                return rows, cols
            print("Размеры должны быть положительными.")
        except ValueError:
            print("Введите целые числа.")


def create_manual(rows, cols):
    arr = np.zeros((rows, cols), dtype=int)
    print("Введите элементы массива:")
    for i in range(rows):
        for j in range(cols):
            while True:
                try:
                    arr[i, j] = int(input(f"  Элемент [{i}][{j}]: "))
                    break
                except ValueError:
                    print("  Нужно целое число.")
    return arr


def create_auto(rows, cols):
    return np.random.randint(0, 101, size=(rows, cols), dtype=int)


def show_array(arr):
    print(arr)

def functions_menu(arr):
    while True:
        print("""
        Выберите функцию (вариант 23):
          1. Ф-ция 16: вывести номера строк, где есть хотя бы один элемент, равный 10
          2. Ф-ция 18: поменять местами первую и последнюю строки
          3. Ф-ция 19: поменять местами первый и последний столбцы
          4. Ф-ция 22: сумма всех чётных элементов массива
          5. Ф-ция 28: все неповторяющиеся элементы массива
          0. Назад
        """)
        choice = input("Ваш выбор: ").strip()

        if choice == "0":
            break

        elif choice == "1":
            rows = func16(arr)
            if rows:
                print("0-based индексы строк:", rows)
                print("Номера строк (1-based):", [i + 1 for i in rows])
            else:
                print("Строк с элементом 10 нет.")

        elif choice == "2":
            arr = func18(arr)
            print("Массив после замены первой и последней строк:")
            show_array(arr)

        elif choice == "3":
            arr = func19(arr)
            print("Массив после замены первого и последнего столбцов:")
            show_array(arr)

        elif choice == "4":
            print("Сумма чётных элементов:", func22(arr))

        elif choice == "5":
            uniq = func28(arr)
            if uniq:
                print("Неповторяющиеся элементы:", uniq)
            else:
                print("Неповторяющихся элементов нет.")

        else:
            print("Нет такого пункта.")

        input("Нажмите Enter, чтобы продолжить...")

    return arr


def func16(arr):
    """16. Номера строк, в которых есть хотя бы один элемент, равный 10."""
    return [i for i in range(arr.shape[0]) if np.any(arr[i] == 10)]


def func18(arr):
    """18. Поменять местами первую и последнюю строки."""
    res = arr.copy()
    if res.shape[0] >= 2:
        res[[0, -1]] = res[[-1, 0]]
    return res


def func19(arr):
    """19. Поменять местами первый и последний столбцы."""
    res = arr.copy()
    if res.shape[1] >= 2:
        res[:, [0, -1]] = res[:, [-1, 0]]
    return res


def func22(arr):
    """22. Сумма всех чётных элементов массива."""
    return int(np.sum(arr[arr % 2 == 0]))


def func28(arr):
    """28. Все неповторяющиеся элементы массива.
    Элемент считается неповторяющимся, если он встречается ровно один раз.
    """
    flat = arr.flatten().tolist()
    cnt = Counter(flat)
    return [x for x in flat if cnt[x] == 1]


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
            rows, cols = input_size()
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
                arr = create_manual(rows, cols)
                print("Массив создан:")
                show_array(arr)

            elif sub == "2":
                arr = create_auto(rows, cols)
                print("Массив создан:")
                show_array(arr)

            elif sub == "3":
                continue

            else:
                print("Нет такого пункта.")

        elif choice == "3":
            if arr is None:
                print("Массив ещё не создан.")
            else:
                show_array(arr)

        elif choice == "4":
            if arr is None:
                print("Сначала создайте массив (пункт 2).")
            else:
                arr = functions_menu(arr)

        elif choice == "5":
            print("Выход.")
            break

        else:
            print("Нет такого пункта.")


if __name__ == "__main__":
    main()