import random
import string


def generate_phone_number():
    """Генерация случайного номера телефона"""
    return f"8{random.randint(900000000, 999999999)}"
