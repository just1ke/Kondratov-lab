from copy import deepcopy
from gui import create_window

a = [
    {'id': 2, 'title': 'Бег', 'category': 'кардио', 'amount': 20, 'completed': False},
    {'id': 1, 'title': 'Python разминка', 'category': 'гибкость', 'amount': 5, 'completed': True},
]
b = deepcopy(a)
root, entry, table, status, buttons = create_window(a)
root.update()
assert len(table.get_children()) == 2
assert table.item(table.get_children()[0], 'values')[0] == '1'
buttons.nametowidget('search').invoke()
assert status.get() == 'Запрос не должен быть пустым'
entry.insert(0, 'PY')
for i in range(3):
    buttons.nametowidget('search').invoke()
    root.update()
    assert len(table.get_children()) == 1
    assert table.item(table.get_children()[0], 'values')[1] == 'Python разминка'
entry.delete(0, 'end')
entry.insert(0, 'БЕГ')
buttons.nametowidget('search').invoke()
assert table.item(table.get_children()[0], 'values')[1] == 'Бег'
entry.delete(0, 'end')
entry.insert(0, 'нет совпадений')
buttons.nametowidget('search').invoke()
assert len(table.get_children()) == 0 and status.get() == 'Ничего не найдено'
buttons.nametowidget('all').invoke()
assert len(table.get_children()) == 2
assert a == b
buttons.nametowidget('close').invoke()
try:
    root.winfo_exists()
except Exception:
    pass
else:
    assert False, 'Окно не закрыто'
root, entry, table, status, buttons = create_window([])
root.update()
assert not table.get_children() and status.get() == 'Записей: 0'
root.destroy()
print('GUI: пустой ввод, кириллица, регистр, повторы, просмотр и закрытие — проверки пройдены')
