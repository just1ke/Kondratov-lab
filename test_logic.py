from copy import deepcopy
from logic import validate_records, add_record, find_records
from logic import set_completed, delete_record, statistics

a = []
validate_records(a)
assert statistics(a) == {'count': 0, 'completed': 0, 'not_completed': 0,
                          'amount': 0, 'categories': {}}
assert find_records(a, 'test') == []
assert set_completed(a, 99, True) is False
assert delete_record(a, 99) is False
add_record(a, '  Python  ', '  учёба  ', 4)
add_record(a, 'Python', 'спорт', 2)
assert a[0]['title'] == 'Python'
assert a[0]['category'] == 'учёба'
assert a[0]['completed'] is False
assert a[0]['id'] == 1 and a[1]['id'] == 2
assert set_completed(a, 2, True) is True
copy = deepcopy(a)
assert [r['id'] for r in find_records(a, 'PY')] == [1, 2]
assert find_records(a, 'нет') == []
assert statistics(a) == {'count': 2, 'completed': 1, 'not_completed': 1,
                          'amount': 6, 'categories': {'учёба': 4, 'спорт': 2}}
assert set_completed(a, 999, True) is False
assert delete_record(a, 999) is False
assert a == copy
assert delete_record(a, 1) is True
assert a[0]['id'] == 2
assert add_record(a, 'Бег', 'спорт', 0)['id'] == 3
assert set_completed(a, 2, False) is True
assert a[0]['completed'] is False
for title, category, amount in [('', 'a', 1), ('a', ' ', 1), ('a', 'b', -1),
                                 ('a', 'b', True), ('a', 'b', 1.5)]:
    copy = deepcopy(a)
    try:
        add_record(a, title, category, amount)
    except ValueError:
        pass
    else:
        assert False, 'Некорректная запись добавлена'
    assert a == copy
for query in ('', '   '):
    try:
        find_records(a, query)
    except ValueError:
        pass
    else:
        assert False, 'Пустой поиск не отклонён'
good = {'id': 1, 'title': 'Бег', 'category': 'спорт', 'amount': 4, 'completed': False}
bad = [{}, [1], [good, good.copy()]]
for key, value in [('id', True), ('id', 0), ('amount', True), ('amount', -1),
                   ('completed', 'false'), ('title', ' '), ('category', None)]:
    r = good.copy()
    r[key] = value
    bad.append([r])
for key in good:
    r = good.copy()
    del r[key]
    bad.append([r])
for b in bad:
    try:
        validate_records(b)
    except ValueError:
        pass
    else:
        assert False, 'Неверный набор не обнаружен'
print('Проверки логики проекта пройдены')
