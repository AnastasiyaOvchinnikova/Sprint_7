import random
import string
from faker import Faker

fake = Faker(locale="ru_RU")  # русская локализация


def generate_random_string(length=8):
    """Генерация случайной строки из букв нижнего регистра (для логина и пароля)"""
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for _ in range(length))


def generate_courier_data():
    """Генерация случайных данных для курьера с помощью Faker"""
    return {
        "login": generate_random_string(8),      # гарантированно уникальный
        "password": generate_random_string(8),   # уникальный пароль
        "firstName": fake.first_name()           # реальное русское имя
    }


def generate_order_data(color=None):
    """Генерация данных для заказа с помощью Faker"""
    order_data = {
        "firstName": fake.first_name(),
        "lastName": fake.last_name(),
        "address": fake.street_address(),
        "metroStation": str(random.randint(1, 10)),
        "phone": fake.phone_number(),
        "rentTime": random.randint(1, 7),
        "deliveryDate": "2025-12-31",
        "comment": fake.sentence()
    }
    if color is not None:
        order_data["color"] = color
    return order_data
