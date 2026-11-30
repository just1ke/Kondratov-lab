from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch
from urllib.error import HTTPError, URLError
import profile_menu


def run(a, profile=None, error=None):
    out = StringIO()
    with patch('builtins.input', side_effect=a), redirect_stdout(out):
        if error is not None:
            with patch('profile_menu.fetch_profile', side_effect=error):
                profile_menu.main()
        elif profile is not None:
            with patch('profile_menu.fetch_profile', return_value=profile) as f:
                profile_menu.main()
                f.assert_called_once_with('test')
        else:
            profile_menu.main()
    return out.getvalue()


s = run(['9', '2', '0'])
assert 'Неизвестная команда' in s
assert 'Логин: demo' in s and 'ID: 1' in s and 'Имя: None' in s
s = run(['1', 'test', '0'], {'login': 'test', 'id': 2, 'name': None})
assert 'Логин: test' in s and 'ID: 2' in s and 'Имя: None' in s
for e, expected in [(URLError('test'), 'Не удалось получить ответ по сети'),
                      (TimeoutError(), 'Не удалось получить ответ по сети'),
                      (HTTPError('url', 404, 'Not Found', {}, None), 'HTTP-ошибка: 404'),
                      (ValueError('Пустой логин'), 'Ошибка данных: Пустой логин')]:
    assert expected in run(['1', 'test', '0'], error=e)
print('Меню профиля: все проверки пройдены (сеть заменена учебным ответом)')
