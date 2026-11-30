def word_counts(text):
    d = {}
    for w in text.lower().split():
        w = w.strip('.,!?;:')
        if w != '':
            d[w] = d.get(w, 0) + 1
    return d


def print_counts(d):
    for w in sorted(d):
        print(w, d[w])


def common_topics(first, second):
    return sorted(set(first) & set(second))


def all_topics(first, second):
    return sorted(set(first) | set(second))


def totals_by_category(records):
    d = {}
    for r in records:
        c = r['category']
        d[c] = d.get(c, 0) + r['amount']
    return d


def titles_in_category(records, category):
    a = []
    for r in records:
        if r['category'] == category:
            a.append(r['title'])
    return a


def sorted_totals(records):
    d = totals_by_category(records)
    return sorted(d.items(), key=lambda p: (-p[1], p[0]))


def main():
    print_counts(word_counts(input('Текст: ')))
    a = input('Темы первого студента через запятую (нижний регистр): ').split(',')
    b = input('Темы второго студента через запятую (нижний регистр): ').split(',')
    a = [s.strip() for s in a if s.strip()]
    b = [s.strip() for s in b if s.strip()]
    print('Общие:', common_topics(a, b))
    print('Все:', all_topics(a, b))

    r = {'title': 'Python', 'hours': 2}
    r['hours'] = 4
    r['completed'] = False
    pair = (r['title'], r['hours'])
    title, hours = pair
    print('Запись:', r)
    print('Пара:', title, hours)

    # Вариант 4: тренировки, amount — минуты.
    records = [
        {'title': 'Утренний бег', 'category': 'кардио', 'amount': 20},
        {'title': 'Велосипед', 'category': 'кардио', 'amount': 30},
        {'title': 'Приседания', 'category': 'силовая', 'amount': 15},
        {'title': 'Отжимания', 'category': 'силовая', 'amount': 10},
        {'title': 'Растяжка', 'category': 'гибкость', 'amount': 10},
    ]
    d = totals_by_category(records)
    for c in sorted(d):
        print(c, d[c], 'мин')
    print('Категории по убыванию суммы:', sorted_totals(records))
    c = input('Категория для поиска: ')
    print(titles_in_category(records, c))


if __name__ == '__main__':
    main()
