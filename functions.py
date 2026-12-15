"""Модуль функций обработки двумерного массива."""


def function_14(array):
    """Деление элементов на максимальный по модулю элемент."""
    max_number = max(
        (number for row in array for number in row),
        key=abs
    )

    if max_number == 0:
        return None

    result = []
    for row in array:
        new_row = []
        for number in row:
            new_row.append(number / max_number)
        result.append(new_row)

    return result


def function_16(array):
    """Поиск строк, содержащих число 10."""
    result = []

    for i, row in enumerate(array):
        if 10 in row:
            result.append(i + 1)

    return result


def function_30(array):
    """Отражение матрицы относительно побочной диагонали."""
    height = len(array)
    width = len(array[0])
    result = []

    for i in range(width):
        row = []
        for j in range(height):
            row.append(array[height - 1 - j][width - 1 - i])
        result.append(row)

    return result


def function_31(array):
    """Сумма положительных элементов строк без нулей."""
    total = 0

    for row in array:
        if 0 not in row:
            for number in row:
                if number > 0:
                    total += number

    return total


def function_32(array):
    """Удаление строки и столбца минимального элемента."""
    min_number = array[0][0]
    min_row = 0
    min_col = 0

    for i, row in enumerate(array):
        for j, number in enumerate(row):
            if number < min_number:
                min_number = number
                min_row = i
                min_col = j

    result = []

    for i, row in enumerate(array):
        if i != min_row:
            new_row = []
            for j, number in enumerate(row):
                if j != min_col:
                    new_row.append(number)
            result.append(new_row)

    return result
