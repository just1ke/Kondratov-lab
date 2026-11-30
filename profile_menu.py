import json
import socket
from pathlib import Path
from urllib.error import HTTPError, URLError
from fetch_profile import fetch_profile


def show_profile(a):
    """Одинаковый вывод для сетевого и локального профиля."""
    print('Логин:', a['login'])
    print('ID:', a.get('id'))
    print('Имя:', a.get('name'))


def main():
    p = Path(__file__).resolve().parent
    while True:
        print('1 — Профиль из сети')
        print('2 — Учебный локальный профиль')
        print('0 — Выход')
        k = input('Команда: ').strip()
        if k == '0':
            return
        if k not in ('1', '2'):
            print('Неизвестная команда')
            continue
        try:
            if k == '1':
                a = fetch_profile(input('Логин GitHub: '))
            else:
                with open(p / 'profile_sample.json', encoding='utf-8') as f:
                    a = json.load(f)
                if type(a) is not dict or type(a.get('login')) is not str:
                    raise ValueError('В файле нет профиля с логином')
            show_profile(a)
        except HTTPError as e:
            print('HTTP-ошибка:', e.code)
        except (URLError, TimeoutError, socket.timeout):
            print('Не удалось получить ответ по сети')
        except (ValueError, UnicodeError) as e:
            print('Ошибка данных:', e)
        except OSError as e:
            print('Ошибка доступа:', e)


if __name__ == '__main__':
    main()
