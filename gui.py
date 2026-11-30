import tkinter as tk
from tkinter import ttk, messagebox
from pathlib import Path
from logic import find_records
from storage import load_records


def create_window(records):
    okno = tk.Tk()
    okno.title('План тренировок — поиск и просмотр')
    okno.geometry('850x400')
    okno.minsize(650, 300)
    ramka = ttk.Frame(okno, padding=12)
    ramka.pack(fill='both', expand=True)
    ttk.Label(ramka, text='Часть названия тренировки:').pack(anchor='w')
    pole = ttk.Entry(ramka)
    pole.pack(fill='x', pady=6)
    knopki = ttk.Frame(ramka)
    knopki.pack(fill='x')
    tab = ttk.Treeview(ramka, columns=('id', 'title', 'category', 'amount', 'status'),
                         show='headings', height=10)
    for key, title, width in [('id', 'ID', 45), ('title', 'Название', 240),
                               ('category', 'Категория', 150), ('amount', 'Минуты', 75),
                               ('status', 'Статус', 150)]:
        tab.heading(key, text=title)
        tab.column(key, width=width, minwidth=40)
    tab.pack(fill='both', expand=True, pady=8)
    msg = tk.StringVar()
    ttk.Label(ramka, textvariable=msg).pack(anchor='w')

    def show(a):
        for item in tab.get_children():
            tab.delete(item)
        for r in sorted(a, key=lambda r: r['id']):
            text = 'выполнено' if r['completed'] else 'не выполнено'
            tab.insert('', 'end', values=(r['id'], r['title'], r['category'], r['amount'], text))
        msg.set('Записей: ' + str(len(a)))

    def search():
        try:
            a = find_records(records, pole.get())
        except ValueError as e:
            msg.set(str(e))
            return
        show(a)
        if not a:
            msg.set('Ничего не найдено')

    def show_all():
        show(records)

    ttk.Button(knopki, name='search', text='Найти', command=search).pack(side='left')
    ttk.Button(knopki, name='all', text='Показать все', command=show_all).pack(side='left', padx=8)
    ttk.Button(knopki, name='close', text='Закрыть', command=okno.destroy).pack(side='right')
    pole.bind('<Return>', lambda event: search())
    show_all()
    pole.focus_set()
    return okno, pole, tab, msg, knopki


def main():
    p = Path(__file__).resolve().parent / 'data.json'
    try:
        records = load_records(p)
    except FileNotFoundError:
        records = []
    except (OSError, ValueError) as e:
        okno = tk.Tk()
        okno.withdraw()
        messagebox.showerror('Ошибка загрузки', str(e), parent=okno)
        okno.destroy()
        return
    okno, pole, tab, msg, knopki = create_window(records)
    okno.mainloop()


if __name__ == '__main__':
    main()
