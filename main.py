"""Набір Python-утиліт: головне меню (лабораторна робота 02)."""
import calculator
import password_generator
import text_tools
import unit_converter


UTILITIES = {
    "1": ("Калькулятор", calculator.run),
    "2": ("Конвертер одиниць", unit_converter.run),
    "3": ("Генератор паролів", password_generator.run),
    "4": ("Аналіз тексту", text_tools.run),
}


def main() -> None:
    """Показує меню і запускає вибрану утиліту, поки не обрано вихід."""
    while True:
        print("\n=== Python-утиліти ===")
        for key, (name, _) in UTILITIES.items():
            print(f"{key}. {name}")
        print("0. Вихід")
        choice = input("Ваш вибір: ").strip()
        if choice == "0":
            break
        if choice in UTILITIES:
            UTILITIES[choice][1]()
        else:
            print("Немає такого пункту")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print()
