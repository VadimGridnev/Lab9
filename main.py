# main.py

from table import row_sums, column_sums, diagonal_pattern, transform


def read_matrix():
    rows = int(input("Введите количество строк: "))
    cols = int(input("Введите количество столбцов: "))
    matrix = []
    for i in range(rows):
        while True:
            line = input(f"Введите строку {i + 1} ({cols} чисел через пробел): ")
            parts = line.split()
            if len(parts) != cols:
                print(f"Ошибка: нужно ровно {cols} чисел, получено {len(parts)}. Повторите ввод.")
                continue
            try:
                row = [int(x) for x in parts]
            except ValueError:
                print("Ошибка: все элементы должны быть целыми числами. Повторите ввод.")
                continue
            matrix.append(row)
            break
    return matrix


def main():
    matrix = read_matrix()

    print("\nИсходная таблица:")
    for row in matrix:
        print(row)

    print("\nСуммы строк:", row_sums(matrix))
    print("Суммы столбцов:", column_sums(matrix))

    while True:
        try:
            size = int(input("\nВведите положительный размер диагонального узора: "))
            if size >= 1:
                break
            print("Размер должен быть >= 1.")
        except ValueError:
            print("Ошибка: введите целое число.")

    print("\nДиагональный узор:")
    for row in diagonal_pattern(size):
        print(row)

    new_matrix = transform(matrix)
    print("\nИсходная таблица:")
    for row in matrix:
        print(row)
    print("Новая таблица (вариант 13: положительные → противоположные):")
    for row in new_matrix:
        print(row)


if __name__ == "__main__":
    main()