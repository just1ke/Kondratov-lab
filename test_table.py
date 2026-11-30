from table import row_sums, column_sums, diagonal_pattern, transform

a = [[1, 2, 3], [4, 5, 6]]
assert row_sums(a) == [6, 15]
assert column_sums(a) == [5, 7, 9]
assert a == [[1, 2, 3], [4, 5, 6]]
assert row_sums([[7]]) == [7]
assert column_sums([[7]]) == [7]
assert row_sums([[1], [-1], [0]]) == [1, -1, 0]
assert column_sums([[1], [-1], [0]]) == [0]
assert row_sums([]) == []
assert column_sums([]) == []
assert transform([]) == []
assert diagonal_pattern(1) == [[0]]
assert diagonal_pattern(3) == [[0, 1, 1], [2, 0, 1], [2, 2, 0]]
a = [[-2, 0, 3], [4, -5, 6]]
b = transform(a)
assert b == [[-2, 0, 0], [4, 0, 6]]
b[0][0] = 99
assert a == [[-2, 0, 3], [4, -5, 6]]
c = diagonal_pattern(2)
c[0][0] = 99
assert c[1] == [2, 0]
print('Проверки таблиц пройдены')
