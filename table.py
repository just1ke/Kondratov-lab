def row_sums(matrix):
    a = []
    for row in matrix:
        a.append(sum(row))
    return a


def column_sums(matrix):
    if not matrix:
        return []
    a = []
    for j in range(len(matrix[0])):
        s = 0
        for i in range(len(matrix)):
            s = s + matrix[i][j]
        a.append(s)
    return a


def diagonal_pattern(size):
    a = []
    for i in range(size):
        row = []
        for j in range(size):
            if i == j:
                row.append(0)
            elif i < j:
                row.append(1)
            else:
                row.append(2)
        a.append(row)
    return a


def transform(matrix):
    # Вариант 4: нечётные элементы заменить нулями.
    a = []
    for row in matrix:
        b = []
        for x in row:
            if x % 2 != 0:
                b.append(0)
            else:
                b.append(x)
        a.append(b)
    return a
