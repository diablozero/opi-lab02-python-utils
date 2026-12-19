"""Генератор надійних паролів."""
import secrets
import string


def generate_password(length: int = 12, digits: bool = True, symbols: bool = True) -> str:
    """Генерує випадковий пароль заданої довжини.

    Використовує модуль secrets (криптографічно стійкий генератор).
    Гарантує щонайменше одну малу й велику літеру, а за потреби - цифру і символ.
    """
    if length < 4:
        raise ValueError("довжина пароля - щонайменше 4 символи")
    groups = [string.ascii_lowercase, string.ascii_uppercase]
    if digits:
        groups.append(string.digits)
    if symbols:
        groups.append("!@#$%^&*-_")
    password = [secrets.choice(group) for group in groups]          # по одному з кожної групи
    alphabet = "".join(groups)
    password += [secrets.choice(alphabet) for _ in range(length - len(password))]
    secrets.SystemRandom().shuffle(password)
    return "".join(password)


def password_strength(password: str) -> str:
    """Оцінює надійність пароля: слабкий, середній або надійний."""
    score = sum([len(password) >= 12, any(c.islower() for c in password), any(c.isupper() for c in password),
                 any(c.isdigit() for c in password), any(not c.isalnum() for c in password)])
    if score <= 2:
        return "слабкий"
    if score <= 4:
        return "середній"
    return "надійний"


def run() -> None:
    """Діалог з користувачем: довжина пароля."""
    text = input("Довжина пароля (Enter - 12): ").strip()
    try:
        password = generate_password(int(text) if text else 12)
        print("Пароль:", password, f"({password_strength(password)})")
    except ValueError as error:
        print("Помилка:", error)
