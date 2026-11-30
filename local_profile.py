import json
from pathlib import Path


def main():
    p = Path(__file__).resolve().parent / 'profile_sample.json'
    try:
        with open(p, encoding='utf-8') as f:
            data = json.load(f)
        print('Логин:', data['login'])
    except (OSError, ValueError, KeyError) as e:
        print('Ошибка чтения профиля:', e)


if __name__ == '__main__':
    main()
