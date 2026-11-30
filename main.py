import json
from pathlib import Path
from logic import add_record, find_records, set_completed, delete_record, statistics
from storage import load_records, save_records


def read_text(text):
    while True:
        s = input(text).strip()
        if s:
            return s
        print('Строка не должна быть пустой')


def read_number(text, minimum):
    while True:
        try:
            n = int(input(text))
        except ValueError:
            print('Нужно целое число')
            continue
        if n >= minimum:
            return n
        print('Минимум:', minimum)


def show(records):
    if not records:
        print('Нет записей')
    for r in sorted(records, key=lambda r: r['id']):
        status = 'выполнено' if r['completed'] else 'не выполнено'
        print(f"{r['id']} | {r['title']} | {r['category']} | {r['amount']} мин | {status}")


def save(path, records):
    try:
        save_records(path, records)
    except (OSError, ValueError) as e:
        print('Не удалось сохранить:', e)
        return False
    print('Данные сохранены')
    return True


def main():
    path = Path(__file__).resolve().parent / 'data.json'
    try:
        records = load_records(path)
    except FileNotFoundError:
        print('Файла нет. Начинаем с пустого списка')
        records = []
    except UnicodeError as e:
        print('Неверная кодировка:', e)
        return
    except json.JSONDecodeError as e:
        print('Повреждённый JSON:', e)
        return
    except ValueError as e:
        print('Неверная структура:', e)
        return
    except OSError as e:
        print('Ошибка чтения:', e)
        return

    while True:
        print('\nПлан тренировок. Вариант 4')
        print('1 — Показать записи')
        print('2 — Добавить тренировку')
        print('3 — Найти по названию')
        print('4 — Установить статус')
        print('5 — Удалить')
        print('6 — Статистика')
        print('7 — Сохранить')
        print('8 — Выйти')
        cmd = input('Команда: ').strip()
        if cmd == '1':
            show(records)
        elif cmd == '2':
            title = read_text('Название: ')
            category = read_text('Категория: ')
            amount = read_number('Продолжительность в минутах: ', 0)
            r = add_record(records, title, category, amount)
            print('Добавлен ID:', r['id'])
        elif cmd == '3':
            a = find_records(records, read_text('Часть названия: '))
            if a:
                show(a)
            else:
                print('Ничего не найдено')
        elif cmd == '4':
            n = read_number('ID: ', 1)
            if not any(r['id'] == n for r in records):
                print('Неизвестный ID')
                continue
            status = input('1 — выполнено, 0 — не выполнено: ').strip()
            while status not in ('0', '1'):
                status = input('Введите 1 или 0: ').strip()
            set_completed(records, n, status == '1')
            print('Статус установлен')
        elif cmd == '5':
            n = read_number('ID: ', 1)
            if not any(r['id'] == n for r in records):
                print('Неизвестный ID')
            elif input('Удалить? да/нет: ').strip().lower() == 'да':
                delete_record(records, n)
                print('Удалено')
            else:
                print('Удаление отменено')
        elif cmd == '6':
            d = statistics(records)
            print('Всего:', d['count'])
            print('Выполнено:', d['completed'])
            print('Не выполнено:', d['not_completed'])
            print('Общая продолжительность:', d['amount'], 'мин')
            for c in sorted(d['categories']):
                print(c, d['categories'][c], 'мин')
        elif cmd == '7':
            save(path, records)
        elif cmd == '8':
            answer = input('Сохранить перед выходом? да/нет: ').strip().lower()
            while answer not in ('да', 'нет'):
                answer = input('Введите да или нет: ').strip().lower()
            if answer == 'нет':
                return
            if save(path, records):
                return
        else:
            print('Неизвестная команда')


if __name__ == '__main__':
    main()
