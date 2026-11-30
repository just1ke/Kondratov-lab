import json
from pathlib import Path
from tempfile import TemporaryDirectory
from storage import load_records, save_records

a = [{'id': 1, 'title': 'Бег', 'category': 'спорт', 'amount': 20,
      'completed': True, 'note': 'дополнительное поле'}]
with TemporaryDirectory() as directory:
    p = Path(directory) / 'data.json'
    try:
        load_records(p)
    except FileNotFoundError:
        pass
    else:
        assert False
    save_records(p, a)
    assert load_records(p) == a
    save_records(p, [])
    assert load_records(p) == []
    for text in ('{broken', '{}', '[{"id": true}]', json.dumps(a + a)):
        p.write_text(text, encoding='utf-8')
        before = p.read_bytes()
        try:
            load_records(p)
        except ValueError:
            pass
        else:
            assert False, 'Ошибка загрузки не обнаружена'
        assert p.read_bytes() == before
    p.write_bytes(b'\xff')
    before = p.read_bytes()
    try:
        load_records(p)
    except UnicodeError:
        pass
    else:
        assert False
    assert p.read_bytes() == before
    # Проверка данных выполняется до открытия на запись.
    try:
        save_records(p, {})
    except ValueError:
        pass
    else:
        assert False
    assert p.read_bytes() == before
    try:
        save_records(Path(directory), a)
    except OSError:
        pass
    else:
        assert False, 'Ошибка записи не передана'
print('Проверки хранения проекта пройдены')
