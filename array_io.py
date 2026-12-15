""" Модуль с функциями, отвечающими за ввод массива по размерам """

import random


def input_size():
    """" Функция запрашивает у пользователя высоту и ширину массива """

    def read_size(parametr):
        while True:
            parametr_size = input(f'Введите {parametr} массива: ')
            if parametr_size.isdigit() and int(parametr_size) != 0:
                print('Отлично!')
                return int(parametr_size)
            print('Ошибка! Убедитесь, что вы ввели целое число больше нуля')

    height_size = read_size('высоту')
    width_size = read_size('ширину')
    return int(height_size), int(width_size)


def create_array(height, width):
    """Функция автоматического создания массива"""

    array = []

    for _ in range(height):
        row = []

        for _ in range(width):
            row.append(random.randint(0, 100))

        array.append(row)

    return array


def create_array_manual(height, width):
    """Функция ручного заполнения массива"""
    array = []
    for i in range(height):
        row = []
        for j in range(width):
            while True:
                try:
                    number = int(input(f'Элемент [{i + 1}][{j + 1}]: '))
                    row.append(number)
                    break
                except ValueError:
                    print('Ошибка: введите целое число.')
        array.append(row)

    print("Отлично, массив готов!")

    return array


def print_array(array):
    """Функция вывода массива на экран"""
    print('--- СОЗДАННЫЙ МАССИВ ---')
    for row in array:
        for number in row:
            print(number, end=' ')
        print()
