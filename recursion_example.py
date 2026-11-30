def factorial(number):
    """Факториал целого числа от 0 до 20, рекурсивный вариант."""
    if number == 0:
        return 1
    return number * factorial(number - 1)


def factorial_loop(number):
    """Факториал целого числа от 0 до 20, цикл."""
    s = 1
    for i in range(1, number + 1):
        s = s * i
    return s


def main():
    print('Число | Рекурсия | Цикл')
    for n in range(21):
        a = factorial(n)
        b = factorial_loop(n)
        print(n, a, b, sep=' | ')
        assert a == b
    print('Все результаты от 0 до 20 совпали')


if __name__ == '__main__':
    main()
