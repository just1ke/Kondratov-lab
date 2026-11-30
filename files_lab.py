def read_matrix(path):
    with open(path, encoding='utf-8') as f:
        lines = f.read().splitlines()
    if not lines:
        raise ValueError('Пустой файл')
    head = lines[0].split()
    if len(head) != 2:
        raise ValueError('Строка 1: нужны два размера')
    try:
        n, m = int(head[0]), int(head[1])
    except ValueError:
        raise ValueError('Строка 1: размеры должны быть целыми') from None
    if n < 1 or m < 1:
        raise ValueError('Строка 1: размеры должны быть положительными')
    if len(lines) != n + 1:
        raise ValueError(f'Ожидалось {n} строк данных, получено {len(lines) - 1}')
    a = []
    for i in range(n):
        parts = lines[i + 1].split()
        if len(parts) != m:
            raise ValueError(f'Строка {i + 2}: нужно {m} чисел')
        try:
            row = [int(x) for x in parts]
        except ValueError:
            raise ValueError(f'Строка {i + 2}: нецелая ячейка') from None
        a.append(row)
    return a


def selected_sum(matrix):
    # Вариант 4: сумма нечётных элементов исходной таблицы.
    s = 0
    for row in matrix:
        for x in row:
            if x % 2 != 0:
                s = s + x
    return s


def export_csv(path, matrix):
    import csv

    with open(path, 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f)
        w.writerows(matrix)
