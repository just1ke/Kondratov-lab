from table import row_sums, column_sums, diagonal_pattern, transform


def read_size(text):
    n = int(input(text))
    while n < 1:
        n = int(input('Нужно положительное целое: '))
    return n


def show(a):
    for row in a:
        print(*row)


def main():
    n = read_size('Строк: ')
    m = read_size('Столбцов: ')
    a = []
    for i in range(n):
        row = [int(x) for x in input('Строка таблицы: ').split()]
        while len(row) != m:
            print('Нужно ровно', m, 'чисел')
            row = [int(x) for x in input('Повторите строку: ').split()]
        a.append(row)
    print('Суммы строк:', row_sums(a))
    print('Суммы столбцов:', column_sums(a))
    print('Исходная таблица:')
    show(a)
    print('Новая таблица:')
    show(transform(a))
    n = read_size('Размер узора: ')
    show(diagonal_pattern(n))


if __name__ == '__main__':
    main()
