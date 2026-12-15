"""""Модуль с главным меню для работы с массивами."""

from array_io import input_size


def main_menu():
    """Функция - меню с 5 пунктами:
    1) Ввод размера массива.
    2) Создание массива, варианты: 1. Автоматически 2. Вручную 3. Назад.
    3) Просмотр созданного массива.
    4) Выполнение функций.
    5) ВЫход.
    """
    array_height = None
    array_width = None

    while True:
        print('--- ГЛАВНОЕ МЕНЮ ---')
        print('1.Ввод размера масcива')
        print('2.Создать массив')
        print('3.Просмотр созданного массива')
        print('4.Выполнение функций')
        print('5.Выход')
        choice = int(input('Введите номер пункта: '))
        if choice == 5:
            break
        elif choice == 1:
            array_height, array_width = input_size()
        elif choice == 2:
            print('Пока не реализовано :(')
        elif choice == 3:
            print('Пока не реализовано :(')


main_menu()
