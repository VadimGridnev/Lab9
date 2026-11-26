# table.py

def row_sums(matrix):
    result = []
    for row in matrix:
        result.append(sum(row))
    return result


def column_sums(matrix):
    if not matrix:
        return []
    cols = len(matrix[0])
    result = []
    for col in range(cols):
        total = 0
        for row in matrix:
            total += row[col]
        result.append(total)
    return result


def diagonal_pattern(size):
    table = []
    for row in range(size):
        line = []
        for column in range(size):
            if row == column:
                line.append(0)
            elif row < column:
                line.append(1)
            else:
                line.append(2)
        table.append(line)
    return table


def transform(matrix):
    """Вариант 13: положительные элементы заменить противоположными."""
    result = []
    for row in matrix:
        new_row = []
        for value in row:
            if value > 0:
                new_row.append(-value)
            else:
                new_row.append(value)
        result.append(new_row)
    return result