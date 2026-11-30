import json
from pathlib import Path
from analysis import validate_todos, completion_counts, top_users, leader_tasks, select_tasks


def read_number(text, minimum):
    while True:
        try:
            n = int(input(text))
        except ValueError:
            print('Нужно целое число')
            continue
        if n < minimum:
            print('Минимум:', minimum)
        else:
            return n


def main():
    folder = Path(__file__).resolve().parent
    try:
        with open(folder / 'todos.json', encoding='utf-8') as f:
            a = json.load(f)
        validate_todos(a)
        user = read_number('ID пользователя: ', 1)
        p = read_number('Порог ID (от 0): ', 0)
        counts = completion_counts(a)
        for u in sorted(counts):
            print('Пользователь:', u, 'Выполнено:', counts[u])
        print('Лидеры:', top_users(counts))
        leaders = leader_tasks(a)
        selected = select_tasks(a, user, p)
        for name, data in [('leaders.json', leaders), ('selected.json', selected)]:
            with open(folder / name, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
        print('Результаты сохранены')
    except FileNotFoundError:
        print('Файл todos.json не найден')
    except UnicodeError as e:
        print('Ошибка кодировки:', e)
    except json.JSONDecodeError as e:
        print('Повреждённый JSON:', e)
    except ValueError as e:
        print('Ошибка структуры:', e)
    except OSError as e:
        print('Ошибка доступа:', e)


if __name__ == '__main__':
    main()
