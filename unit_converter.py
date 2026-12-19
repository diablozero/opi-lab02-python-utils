"""Конвертер одиниць: довжина та температура."""

LENGTH = {"мм": 0.001, "см": 0.01, "м": 1, "км": 1000, "дюйм": 0.0254, "фут": 0.3048, "миля": 1609.344}


def convert_length(value: float, source: str, target: str) -> float:
    """Переводить довжину між одиницями зі словника LENGTH (через метри)."""
    if source not in LENGTH or target not in LENGTH:
        raise ValueError(f"відомі одиниці: {', '.join(LENGTH)}")
    return value * LENGTH[source] / LENGTH[target]


def celsius_to_fahrenheit(celsius: float) -> float:
    """Переводить градуси Цельсія у Фаренгейта."""
    return celsius * 9 / 5 + 32


def fahrenheit_to_celsius(fahrenheit: float) -> float:
    """Переводить градуси Фаренгейта у Цельсія."""
    return (fahrenheit - 32) * 5 / 9


def run() -> None:
    """Діалог з користувачем: «5 км м» або «36.6 C»."""
    parts = input("Значення та одиниці (5 км м) або температура (36.6 C / 98 F): ").split()
    try:
        if len(parts) == 3:
            print("Результат:", round(convert_length(float(parts[0]), parts[1], parts[2]), 6), parts[2])
        elif len(parts) == 2 and parts[1].upper() in ("C", "F"):
            value = float(parts[0])
            if parts[1].upper() == "C":
                print(f"{value} °C = {celsius_to_fahrenheit(value):.1f} °F")
            else:
                print(f"{value} °F = {fahrenheit_to_celsius(value):.1f} °C")
        else:
            print("Незрозумілий запит")
    except ValueError as error:
        print("Помилка:", error)
