import allure
import pytest
import requests
from data import BASE_URL, COURIER_ENDPOINT, ERROR_MISSING_CREATE_FIELDS, ERROR_COURIER_ALREADY_EXISTS
from helpers import generate_courier_data


@allure.feature("Создание курьера")
class TestCreateCourier:

    @allure.title("Курьера можно создать")
    def test_create_courier_success(self):
        courier_data = generate_courier_data()
        response = requests.post(f"{BASE_URL}{COURIER_ENDPOINT}", json=courier_data)
        
        assert response.status_code == 201
        assert response.json() == {"ok": True}

    @allure.title("Нельзя создать двух одинаковых курьеров")
    def test_create_duplicate_courier_fails(self):
        courier_data = generate_courier_data()
        # Создаём первого курьера
        requests.post(f"{BASE_URL}{COURIER_ENDPOINT}", json=courier_data)
        # Пытаемся создать второго такого же
        response = requests.post(f"{BASE_URL}{COURIER_ENDPOINT}", json=courier_data)
        
        assert response.status_code == 409
        assert response.json()["message"] == ERROR_COURIER_ALREADY_EXISTS

    @allure.title("Запрос возвращает ошибку при отсутствии обязательного поля")
    @pytest.mark.parametrize("missing_field", ["login", "password"])  # firstName — необязательное поле
    def test_create_courier_missing_field(self, missing_field):
        courier_data = generate_courier_data()
        del courier_data[missing_field]
        
        response = requests.post(f"{BASE_URL}{COURIER_ENDPOINT}", json=courier_data)
        
        assert response.status_code == 400
        assert response.json()["message"] == ERROR_MISSING_CREATE_FIELDS

    @allure.title("Нельзя создать курьера с уже существующим логином")
    def test_create_courier_existing_login_fails(self):
        courier_data = generate_courier_data()
        # Создаём первого курьера
        requests.post(f"{BASE_URL}{COURIER_ENDPOINT}", json=courier_data)
        
        # Пытаемся создать второго с таким же логином, но другими данными
        duplicate_data = {
            "login": courier_data["login"],
            "password": "different_password",
            "firstName": "DifferentName"
        }
        response = requests.post(f"{BASE_URL}{COURIER_ENDPOINT}", json=duplicate_data)
        
        assert response.status_code == 409
        assert response.json()["message"] == ERROR_COURIER_ALREADY_EXISTS