def validate_todos(data):
    if type(data) is not list:
        raise ValueError('Корень должен быть списком')
    ids = set()
    for i, r in enumerate(data):
        if type(r) is not dict:
            raise ValueError(f'Запись {i}: нужен словарь')
        for key in ('id', 'userId'):
            if type(r.get(key)) is not int or r[key] <= 0:
                raise ValueError(f'Запись {i}: неверное поле {key}')
        if r['id'] in ids:
            raise ValueError(f"Повторный id: {r['id']}")
        ids.add(r['id'])
        if type(r.get('title')) is not str or not r['title'].strip():
            raise ValueError(f'Запись {i}: пустое или неверное название')
        if type(r.get('completed')) is not bool:
            raise ValueError(f'Запись {i}: completed должен быть bool')


def completion_counts(todos):
    d = {}
    for r in todos:
        user = r['userId']
        d[user] = d.get(user, 0)
        if r['completed']:
            d[user] = d[user] + 1
    return d


def top_users(counts):
    if not counts or max(counts.values()) == 0:
        return []
    best = max(counts.values())
    a = []
    for user in sorted(counts):
        if counts[user] == best:
            a.append(user)
    return a


def leader_tasks(todos):
    users = top_users(completion_counts(todos))
    a = []
    for r in todos:
        if r['userId'] in users and r['completed']:
            a.append(r.copy())
    return a


def select_tasks(todos, user_id, parameter=None):
    # Вариант 4: id задачи строго больше порога.
    a = []
    for r in todos:
        if r['userId'] == user_id and r['id'] > parameter:
            a.append(r.copy())
    return a
