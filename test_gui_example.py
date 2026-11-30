from unittest.mock import patch
from tkinter import ttk
import gui_example

root = gui_example.tk.Tk()
errors = []


def check():
    try:
        widgets = root.winfo_children()
        entry = next(w for w in widgets if isinstance(w, ttk.Entry))
        button = next(w for w in widgets if isinstance(w, ttk.Button))
        label = next(w for w in widgets if isinstance(w, ttk.Label))
        button.invoke()
        assert root.getvar(label.cget('textvariable')) == 'Название не должно быть пустым'
        entry.insert(0, '  Тренировка  ')
        for i in range(3):
            button.invoke()
            assert root.getvar(label.cget('textvariable')) == 'Тренировка'
    except Exception as e:
        errors.append(e)
    finally:
        root.destroy()


root.after(100, check)
with patch.object(gui_example.tk, 'Tk', return_value=root):
    gui_example.main()
if errors:
    raise errors[0]
print('Пример GUI: пустая строка, кириллица, повторные нажатия, закрытие — проверки пройдены')
