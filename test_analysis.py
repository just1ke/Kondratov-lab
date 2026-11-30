import json
from pathlib import Path
from tempfile import TemporaryDirectory
from analysis import validate_todos, completion_counts, top_users, leader_tasks, select_tasks

with open(Path(__file__).resolve().parent / 'todos.json', encoding='utf-8') as f:
    a = json.load(f)
copy = [r.copy() for r in a]
validate_todos(a)
assert completion_counts(a) == {5: 2, 10: 2}
assert top_users(completion_counts(a)) == [5, 10]
assert [r['id'] for r in leader_tasks(a)] == [1, 3, 4, 5]
assert completion_counts([]) == {}
assert top_users({}) == []
assert leader_tasks([]) == []
b = [dict(r, completed=False) for r in a]
assert completion_counts(b) == {5: 0, 10: 0}
assert top_users(completion_counts(b)) == []
assert leader_tasks(b) == []
assert top_users({5: 1, 10: 2}) == [10]
assert top_users({10: 2, 5: 2}) == [5, 10]
assert [r['id'] for r in select_tasks(a, 5, 2)] == [5]
assert [r['id'] for r in select_tasks(a, 5, 0)] == [1, 2, 5]
assert select_tasks(a, 999, 0) == []
assert select_tasks(a, 5, 5) == []
assert a == copy
bad = [{}, a + [a[0].copy()]]
for key, value in [('userId', None), ('completed', 'false'), ('id', True),
                   ('id', 0), ('title', ' '), ('userId', False)]:
    b = [r.copy() for r in a]
    if value is None:
        del b[0][key]
    else:
        b[0][key] = value
    bad.append(b)
bad.append([1])
for b in bad:
    try:
        validate_todos(b)
    except ValueError:
        pass
    else:
        assert False, 'Неверная структура не обнаружена'
with TemporaryDirectory() as directory:
    p = Path(directory) / 'selected.json'
    selected = select_tasks(a, 5, 2)
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(selected, f, ensure_ascii=False, indent=2)
    with open(p, encoding='utf-8') as f:
        assert json.load(f) == selected
print('Проверки JSON пройдены')
