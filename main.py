"""""Модуль с главным меню для работы с массивами."""

from array_io import input_size


def input_choice():
    """ Функция проверяет ввод пользователя, исключая ошибки ввода """

    while True:
        try:
            user_choice = int(input('Введите номер пункта: '))
            if 1 <= user_choice <= 5:
                print(f"Отлично! Вы выбрали: {user_choice}")
                break
            print("Ошибка: число должно быть строго от 1 до 5.")
        except ValueError:
            print('Ошибка: нужно ввести целое число, а не буквы или дробь.')
    return user_choice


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
        choice = input_choice()
        if choice == 1:
            array_height, array_width = input_size()
        elif choice == 2:
            print('Пока не реализовано :(')
        elif choice == 3:
            print('Пока не реализовано :(')
        elif choice == 5:
            break


main_menu()
