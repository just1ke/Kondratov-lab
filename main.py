from pathlib import Path
from files_lab import read_matrix, selected_sum, export_csv
from table import row_sums, column_sums


def read_positive_integer():
    while True:
        try:
            n = int(input('Положительное целое число: '))
        except ValueError:
            print('Не целое число')
            continue
        if n <= 0:
            print('Должно быть больше нуля')
        else:
            return n


def main():
    print('Принято:', read_positive_integer())
    folder = Path(__file__).resolve().parent
    try:
        a = read_matrix(folder / 'matrix.txt')
        text = 'Суммы строк: ' + ' '.join(str(x) for x in row_sums(a)) + '\n'
        text += 'Суммы столбцов: ' + ' '.join(str(x) for x in column_sums(a)) + '\n'
        text += 'Результат варианта: ' + str(selected_sum(a)) + '\n'
        # До этой точки отчёт не открывается на запись.
        (folder / 'report.txt').write_text(text, encoding='utf-8')
        export_csv(folder / 'matrix.csv', a)
    except FileNotFoundError:
        print('Входной файл не найден')
    except UnicodeError as e:
        print('Неверная кодировка:', e)
    except ValueError as e:
        print('Ошибка формата:', e)
    except OSError as e:
        print('Ошибка доступа к файлу:', e)
    else:
        print(text, end='')
        print('Отчёт сохранён')
        print('Таблица сохранена в matrix.csv')


if __name__ == '__main__':
    main()
