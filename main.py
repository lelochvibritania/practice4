"""Модуль с главным меню для работы с массивами."""

from array_io import (
    input_size,
    create_array,
    create_array_manual,
    print_array
)

from functions import (
    function_14,
    function_16,
    function_30,
    function_31,
    function_32
)


def input_choice():
    """Функция проверки ввода пользователя"""
    while True:
        try:
            user_choice = int(input('Введите номер пункта: '))
            if 1 <= user_choice <= 5:
                return user_choice
            print('Ошибка: число должно быть от 1 до 5.')
        except ValueError:
            print('Ошибка: введите целое число.')


def create_array_menu(height, width):
    """Подменю создания массива"""
    while True:
        print('--- СОЗДАНИЕ МАССИВА ---')
        print('1. Автоматическое заполнение')
        print('2. Ручное заполнение')
        print('3. Назад')

        choice = input('Введите номер пункта: ')

        if choice == '1':
            return create_array(height, width)
        if choice == '2':
            return create_array_manual(height, width)
        if choice == '3':
            return None

        print('Ошибка: выберите пункт от 1 до 3.')


def prepare_array(height, width, array):
    """Проверка размеров и создание массива"""
    if height is None or width is None:
        print('Сначала введите размеры массива!')
        return array

    new_array = create_array_menu(height, width)

    if new_array is not None:
        return new_array

    return array


def show_function_result(result):
    """Вывод результата обработки массива"""
    if result is None:
        print('Ошибка: все элементы равны нулю!')
    elif not result or not result[0]:
        print('Полученный массив пуст.')
    else:
        print_array(result)


def show_row_numbers(array):
    """Вывод номеров строк, содержащих число 10"""
    result = function_16(array)

    if result:
        print('Номера строк:', *result)
    else:
        print('Строки с числом 10 отсутствуют.')


def array_functions_menu(array):
    """Подменю выполнения функций"""
    while True:
        print('--- ВЫПОЛНЕНИЕ ФУНКЦИЙ ---')
        print('1. Деление на максимальный по модулю элемент')
        print('2. Поиск строк, содержащих число 10')
        print('3. Отражение относительно побочной диагонали')
        print('4. Сумма положительных элементов строк без нулей')
        print('5. Удаление строки и столбца минимального элемента')
        print('6. Назад')

        choice = input('Введите номер пункта: ')

        if choice == '6':
            break

        if choice == '1':
            show_function_result(function_14(array))
        elif choice == '2':
            show_row_numbers(array)
        elif choice == '3':
            print_array(function_30(array))
        elif choice == '4':
            print('Сумма элементов:', function_31(array))
        elif choice == '5':
            show_function_result(function_32(array))
        else:
            print('Ошибка: выберите пункт от 1 до 6.')


def main_menu():
    """Функция главного меню"""
    array_height = None
    array_width = None
    array = None

    while True:
        print('--- ГЛАВНОЕ МЕНЮ ---')
        print('1. Ввод размера массива')
        print('2. Создать массив')
        print('3. Просмотр созданного массива')
        print('4. Выполнение функций')
        print('5. Выход')

        choice = input_choice()

        if choice == 5:
            print('Программа завершена.')
            break

        if choice == 1:
            array_height, array_width = input_size()

        elif choice == 2:
            array = prepare_array(
                array_height, array_width, array
            )

        elif choice == 3:
            if array is None:
                print('Ошибка: сначала создайте массив!')
            else:
                print_array(array)

        elif choice == 4:
            if array is None:
                print('Ошибка: сначала создайте массив!')
            else:
                array_functions_menu(array)


if __name__ == '__main__':
    main_menu()
