"""Інструменти для роботи з текстом."""


def word_count(text: str) -> int:
    """Повертає кількість слів у тексті."""
    return len(text.split())


def is_palindrome(text: str) -> bool:
    """Перевіряє, чи читається текст однаково в обидва боки (без пробілів і розділових знаків)."""
    letters = [c.lower() for c in text if c.isalnum()]
    return bool(letters) and letters == letters[::-1]


def run() -> None:
    """Діалог з користувачем: аналіз введеного тексту."""
    text = input("Текст: ")
    print("Слів:", word_count(text), "| символів:", len(text), "| паліндром:", "так" if is_palindrome(text) else "ні")
