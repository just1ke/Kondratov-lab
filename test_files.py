from pathlib import Path
from tempfile import TemporaryDirectory
from files_lab import read_matrix, selected_sum

with TemporaryDirectory() as directory:
    p = Path(directory) / 'matrix.txt'
    p.write_text('1 2\n7 -1\n', encoding='utf-8')
    assert read_matrix(p) == [[7, -1]]
    p.write_text('1 1\n0\n', encoding='utf-8')
    assert read_matrix(p) == [[0]]
    bad = ['', '0 3\n', 'a 2\n', '1\n', '1 2\n1\n', '1 2\n1 x\n',
           '1 1\n1\n2\n', '1 1\n1\n\n', '1 1\n\n']
    for text in bad:
        p.write_text(text, encoding='utf-8')
        try:
            read_matrix(p)
        except ValueError as e:
            if text in ('1 2\n1\n', '1 2\n1 x\n'):
                assert '2' in str(e)
        else:
            assert False, 'Ошибка формата не обнаружена'
    try:
        read_matrix(Path(directory) / 'missing.txt')
    except FileNotFoundError:
        pass
    else:
        assert False, 'Отсутствующий файл не обнаружен'
    p.write_bytes(b'\xff')
    try:
        read_matrix(p)
    except UnicodeError:
        pass
    else:
        assert False, 'Ошибка кодировки не обнаружена'
assert selected_sum([[1, -2, 3], [4, 0, -6]]) == 4
assert selected_sum([[2, 4]]) == 0
assert selected_sum([[-3]]) == -3
assert selected_sum([]) == 0
print('Проверки файлов пройдены')


import csv
from files_lab import export_csv
with TemporaryDirectory() as directory:
    p = Path(directory) / 'matrix.csv'
    a = [[1, -2, 3], [4, 0, -6]]
    export_csv(p, a)
    with open(p, encoding='utf-8', newline='') as f:
        b = [[int(x) for x in row] for row in csv.reader(f)]
    assert b == a
    assert a == [[1, -2, 3], [4, 0, -6]]
    export_csv(p, [])
    assert p.read_text(encoding='utf-8') == ''
    # writer корректно экранирует разделитель и кавычки в общем случае.
    export_csv(p, [['a,b', 'c"d']])
    with open(p, encoding='utf-8', newline='') as f:
        assert list(csv.reader(f)) == [['a,b', 'c"d']]
print('Экспорт CSV: все проверки пройдены')
