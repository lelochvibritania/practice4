"""Модуль с главным меню для работы с массивами."""

from array_io import input_size, create_array, create_array_manual, print_array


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
        elif choice == '2':
            return create_array_manual(height, width)
        elif choice == '3':
            return None
        else:
            print('Ошибка: выберите пункт от 1 до 3.')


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
            break

        elif choice == 1:
            array_height, array_width = input_size()

        elif choice == 2:
            if array_height is None or array_width is None:
                print('Сначала введите размеры массива!')
            else:
                new_array = create_array_menu(
                    array_height, array_width
                )
                if new_array is not None:
                    array = new_array

        elif choice == 3:
            if array is None:
                print('Ошибка: сначала создайте массив!')
            else:
                print_array(array)

        elif choice == 4:
            print('Пока не реализовано :(')


main_menu()
