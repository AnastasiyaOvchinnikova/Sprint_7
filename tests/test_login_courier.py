import allure
import pytest
import requests
from data import BASE_URL, LOGIN_ENDPOINT, ERROR_LOGIN_OR_PASSWORD_INCORRECT, ERROR_MISSING_LOGIN_FIELDS


@allure.feature("Логин курьера")
class TestLoginCourier:

    @allure.title("Курьер может авторизоваться")
    def test_login_success(self, create_courier_and_return_data):
        courier_data, _ = create_courier_and_return_data
        response = requests.post(
            f"{BASE_URL}{LOGIN_ENDPOINT}",
            json={"login": courier_data["login"], "password": courier_data["password"]}
        )
        
        assert response.status_code == 200
        assert "id" in response.json()
        assert isinstance(response.json()["id"], int)

    @allure.title("Авторизация с неверным логином возвращает ошибку")
    def test_login_invalid_login_fails(self, create_courier_and_return_data):
        courier_data, _ = create_courier_and_return_data
        response = requests.post(
            f"{BASE_URL}{LOGIN_ENDPOINT}",
            json={"login": "invalid_" + courier_data["login"], "password": courier_data["password"]}
        )
        
        assert response.status_code == 404
        assert response.json()["message"] == ERROR_LOGIN_OR_PASSWORD_INCORRECT

    @allure.title("Авторизация с неверным паролем возвращает ошибку")
    def test_login_invalid_password_fails(self, create_courier_and_return_data):
        courier_data, _ = create_courier_and_return_data
        response = requests.post(
            f"{BASE_URL}{LOGIN_ENDPOINT}",
            json={"login": courier_data["login"], "password": "invalid_password"}
        )
        
        assert response.status_code == 404
        assert response.json()["message"] == ERROR_LOGIN_OR_PASSWORD_INCORRECT

    @allure.title("Авторизация без обязательного поля возвращает ошибку")
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_login_missing_field_fails(self, missing_field):
        """
        Проверка отсутствия обязательных полей.
    
        Ожидаемый результат согласно документации: 400 Bad Request.
    
        Известная проблема: при отсутствии поля "password" сервер возвращает 
        504 Gateway Timeout вместо 400. Это баг учебного сервера, 
        который подтверждён куратором. Тест оставлен как есть для 
        демонстрации реального поведения API.
        """
        payload = {"login": "test", "password": "test"}
        del payload[missing_field]
        response = requests.post(f"{BASE_URL}{LOGIN_ENDPOINT}", json=payload)
        
        assert response.status_code == 400
        assert response.json()["message"] == ERROR_MISSING_LOGIN_FIELDS

    @allure.title("Авторизация с несуществующим пользователем возвращает ошибку")
    def test_login_nonexistent_user_fails(self):
        response = requests.post(
            f"{BASE_URL}{LOGIN_ENDPOINT}",
            json={"login": "no_such_user_12345", "password": "no_password"}
        )
        
        assert response.status_code == 404
        assert response.json()["message"] == ERROR_LOGIN_OR_PASSWORD_INCORRECT