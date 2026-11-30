from collections_lab import word_counts, common_topics, all_topics
from collections_lab import totals_by_category, titles_in_category

assert word_counts('Python, python! SQL') == {'python': 2, 'sql': 1}
assert word_counts('!!!') == {}
assert word_counts('') == {}
a = ['python', 'sql', 'python']
b = ['sql', 'git']
assert common_topics(a, b) == ['sql']
assert all_topics(a, b) == ['git', 'python', 'sql']
assert common_topics([], b) == []
assert all_topics([], b) == ['git', 'sql']
assert common_topics(a, []) == []
assert all_topics(a, []) == ['python', 'sql']
r = [
    {'title': 'A', 'category': 'основное', 'amount': 4},
    {'title': 'B', 'category': 'дополнительное', 'amount': 2},
    {'title': 'C', 'category': 'основное', 'amount': 3},
]
copy = [x.copy() for x in r]
assert totals_by_category(r) == {'основное': 7, 'дополнительное': 2}
assert titles_in_category(r, 'основное') == ['A', 'C']
assert titles_in_category(r, 'нет') == []
assert totals_by_category([]) == {}
assert titles_in_category([], 'нет') == []
assert r == copy
print('Проверки коллекций пройдены')


from collections_lab import sorted_totals
assert sorted_totals([]) == []
a = [
    {'title': 'A', 'category': 'б', 'amount': 4},
    {'title': 'B', 'category': 'а', 'amount': 4},
    {'title': 'C', 'category': 'в', 'amount': 5},
]
b = [r.copy() for r in a]
assert sorted_totals(a) == [('в', 5), ('а', 4), ('б', 4)]
assert a == b
print('Сортировка пар: все проверки пройдены')
