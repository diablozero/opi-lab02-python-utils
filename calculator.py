"""Калькулятор: чотири арифметичні дії та піднесення до степеня."""


def calculate(a: float, operator: str, b: float) -> float:
    """Виконує дію operator над числами a і b.

    Підтримувані дії: + - * / ^. Для невідомої дії або ділення
    на нуль генерує ValueError з поясненням.
    """
    if operator == "+":
        return a + b
    if operator == "-":
        return a - b
    if operator == "*":
        return a * b
    if operator == "/":
        if b == 0:
            raise ValueError("ділення на нуль")
        return a / b
    if operator == "^":
        return a ** b
    raise ValueError(f"невідома дія «{operator}»")


def run() -> None:
    """Діалог з користувачем: введення виразу виду «2 + 3»."""
    expression = input("Вираз (наприклад, 2 + 3): ").split()
    if len(expression) != 3:
        print("Потрібно: число, дія, число через пробіл")
        return
    try:
        a, operator, b = float(expression[0]), expression[1], float(expression[2])
        print("Результат:", calculate(a, operator, b))
    except ValueError as error:
        print("Помилка:", error)
