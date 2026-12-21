import numpy as np
from collections import Counter

# Константы
DEFAULT_MIN = 0
DEFAULT_MAX = 100
TARGET_VALUE = 10
MIN_SWAP_SIZE = 2

# ---------- ВСПОМОГАТЕЛЬНЫЕ ФУНКЦИИ ----------

def read_int(prompt, min_val=None):
    """Безопасное чтение целого числа с проверкой минимального значения."""
    while True:
        try:
            value = int(input(prompt))
            if min_val is not None and value < min_val:
                print(f"Значение должно быть не меньше {min_val}.")
                continue
            return value
        except ValueError:
            print("Ошибка: введите целое число.")

def input_size():
    rows = read_int("Введите количество строк (высота): ", min_val=1)
    cols = read_int("Введите количество столбцов (ширина): ", min_val=1)
    return rows, cols

def create_manual(rows, cols):
    arr = np.zeros((rows, cols), dtype=int)
    print("Введите элементы массива:")
    for i in range(rows):
        for j in range(cols):
            arr[i, j] = read_int(f"  Элемент [{i}][{j}]: ")
    return arr

def create_auto(rows, cols):
    return np.random.randint(DEFAULT_MIN, DEFAULT_MAX + 1, size=(rows, cols), dtype=int)

def show_array(arr):
    print(arr)

def functions_menu(arr):
    while True:
        print("\nВыберите функцию (вариант 23):")
        print(f"  1. Ф-ция 16: вывести номера строк, где есть элемент {TARGET_VALUE}")
        print("  2. Ф-ция 18: поменять местами первую и последнюю строки")
        print("  3. Ф-ция 19: поменять местами первый и последний столбцы")
        print("  4. Ф-ция 22: сумма всех чётных элементов массива")
        print("  5. Ф-ция 28: все неповторяющиеся элементы массива")
        print("  0. Назад")
        choice = input("Ваш выбор: ").strip()

        if choice == "0":
            break
        elif choice == "1":
            rows = func16(arr)
            if rows:
                print("0-based индексы строк:", rows)
                print("Номера строк (1-based):", [i + 1 for i in rows])
            else:
                print(f"Строк с элементом {TARGET_VALUE} нет.")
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
    return [i for i in range(arr.shape[0]) if np.any(arr[i] == TARGET_VALUE)]

def func18(arr):
    res = arr.copy()
    if res.shape[0] >= MIN_SWAP_SIZE:
        res[[0, -1]] = res[[-1, 0]]
    return res

def func19(arr):
    res = arr.copy()
    if res.shape[1] >= MIN_SWAP_SIZE:
        res[:, [0, -1]] = res[:, [-1, 0]]
    return res

def func22(arr):
    return int(np.sum(arr[arr % 2 == 0]))

def func28(arr):
    flat = arr.flatten().tolist()
    cnt = Counter(flat)
    return [x for x in flat if cnt[x] == 1]

def main():
    rows = cols = 0
    arr = None

    while True:
        print("\nМеню:")
        print("  1. Ввод размера массива")
        print("  2. Создание массива")
        print("  3. Просмотр созданного массива")
        print("  4. Выполнение функций")
        print("  5. Выход")
        choice = input("Ваш выбор: ").strip()

        if choice == "1":
            rows, cols = input_size()
            arr = None
            print(f"Размер задан: {rows}x{cols}. Теперь создайте массив.")
        elif choice == "2":
            if rows == 0 or cols == 0:
                print("Сначала введите размер массива (пункт 1).")
                continue

            print("\nСоздание массива:")
            print("  1. Вручную")
            print(f"  2. Автоматически (случайные целые от {DEFAULT_MIN} до {DEFAULT_MAX})")
            print("  3. Назад")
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
