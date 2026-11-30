def validate_records(records):
    """Проверить весь список без изменения. При ошибке — ValueError."""
    if type(records) is not list:
        raise ValueError('Корень должен быть списком')
    ids = set()
    for i, r in enumerate(records):
        if type(r) is not dict:
            raise ValueError(f'Запись {i}: нужен словарь')
        if type(r.get('id')) is not int or r['id'] < 1:
            raise ValueError(f'Запись {i}: неверный id')
        if r['id'] in ids:
            raise ValueError(f"Повторный id: {r['id']}")
        ids.add(r['id'])
        for key in ('title', 'category'):
            if type(r.get(key)) is not str or not r[key].strip():
                raise ValueError(f'Запись {i}: неверное поле {key}')
        if type(r.get('amount')) is not int or r['amount'] < 0:
            raise ValueError(f'Запись {i}: amount должен быть целым от 0')
        if type(r.get('completed')) is not bool:
            raise ValueError(f'Запись {i}: completed должен быть bool')


def add_record(records, title, category, amount):
    """Добавить запись в список и вернуть её. Неверные поля — ValueError."""
    if type(title) is not str or not title.strip():
        raise ValueError('Название не должно быть пустым')
    if type(category) is not str or not category.strip():
        raise ValueError('Категория не должна быть пустой')
    if type(amount) is not int or amount < 0:
        raise ValueError('Количество должно быть целым от 0')
    n = 0
    for r in records:
        if r['id'] > n:
            n = r['id']
    r = {'id': n + 1, 'title': title.strip(), 'category': category.strip(),
         'amount': amount, 'completed': False}
    records.append(r)
    return r


def find_records(records, query):
    """Вернуть копии найденных записей; список не меняется. Пустой запрос — ValueError."""
    if type(query) is not str or not query.strip():
        raise ValueError('Запрос не должен быть пустым')
    q = query.strip().lower()
    a = []
    for r in records:
        if q in r['title'].lower():
            a.append(r.copy())
    return a


def set_completed(records, record_id, completed):
    """Изменить статус: True при успехе, False для неизвестного ID."""
    if type(record_id) is not int or record_id < 1:
        raise ValueError('Неверный ID')
    if type(completed) is not bool:
        raise ValueError('Статус должен быть bool')
    for r in records:
        if r['id'] == record_id:
            r['completed'] = completed
            return True
    return False


def delete_record(records, record_id):
    """Удалить по ID: True при успехе, False для неизвестного ID."""
    if type(record_id) is not int or record_id < 1:
        raise ValueError('Неверный ID')
    for i in range(len(records)):
        if records[i]['id'] == record_id:
            records.pop(i)
            return True
    return False


def statistics(records):
    """Вернуть статистику, не меняя записи. Категории сравниваются после strip."""
    done = 0
    total = 0
    d = {}
    for r in records:
        if r['completed']:
            done = done + 1
        total = total + r['amount']
        c = r['category'].strip()
        d[c] = d.get(c, 0) + r['amount']
    return {'count': len(records), 'completed': done,
            'not_completed': len(records) - done, 'amount': total,
            'categories': d}
