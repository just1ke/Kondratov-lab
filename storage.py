import json
from logic import validate_records


def load_records(path):
    """Прочитать и проверить весь JSON. Ошибки передаются вызывающему коду."""
    with open(path, encoding='utf-8') as f:
        a = json.load(f)
    validate_records(a)
    return a


def save_records(path, records):
    """Проверить и записать список; ошибки не скрываются, список не меняется."""
    validate_records(records)
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(records, f, ensure_ascii=False, indent=2)
