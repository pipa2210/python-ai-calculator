def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Деление на ноль невозможно.")
    return a / b


def parse_number(value):
    try:
        return float(value)
    except ValueError as exc:
        raise ValueError("Введено не число.") from exc


def main():
    operations = {
        "+": add,
        "-": subtract,
        "*": multiply,
        "/": divide,
    }

    print("=" * 40)
    print("Добро пожаловать в консольный калькулятор!")
    print("Доступные операции: +  -  *  /")
    print("Введите 'exit' в любой момент для выхода.")
    print("=" * 40)

    while True:
        print("-" * 40)
        first_input = input("Введите первое число: ").strip()
        if first_input.lower() == "exit":
            break

        operator = input("Введите операцию (+, -, *, /): ").strip()
        if operator.lower() == "exit":
            break

        second_input = input("Введите второе число: ").strip()
        if second_input.lower() == "exit":
            break

        if operator not in operations:
            print("Ошибка: неизвестная операция.")
            continue

        try:
            first_number = parse_number(first_input)
            second_number = parse_number(second_input)
            result = operations[operator](first_number, second_number)
            print(f"Результат: {first_number} {operator} {second_number} = {result}")
        except ZeroDivisionError as error:
            print(f"Ошибка: {error}")
        except ValueError as error:
            print(f"Ошибка: {error}")

    print("-" * 40)
    print("Калькулятор завершил работу. До свидания!")
    print("=" * 40)


if __name__ == "__main__":
    main()
