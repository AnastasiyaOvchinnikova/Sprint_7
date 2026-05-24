import allure
import pytest
import requests
from data import BASE_URL, ORDER_ENDPOINT
from helpers import generate_order_data


@allure.feature("Создание заказа")
class TestCreateOrder:

    @allure.title("Создание заказа с цветом BLACK")
    def test_create_order_black_color(self):
        order_data = generate_order_data(color=["BLACK"])
        response = requests.post(f"{BASE_URL}{ORDER_ENDPOINT}", json=order_data)
        
        assert response.status_code == 201
        assert "track" in response.json()
        assert isinstance(response.json()["track"], int)

    @allure.title("Создание заказа с цветом GREY")
    def test_create_order_grey_color(self):
        order_data = generate_order_data(color=["GREY"])
        response = requests.post(f"{BASE_URL}{ORDER_ENDPOINT}", json=order_data)
        
        assert response.status_code == 201
        assert "track" in response.json()

    @allure.title("Создание заказа с обоими цветами")
    def test_create_order_both_colors(self):
        order_data = generate_order_data(color=["BLACK", "GREY"])
        response = requests.post(f"{BASE_URL}{ORDER_ENDPOINT}", json=order_data)
        
        assert response.status_code == 201
        assert "track" in response.json()

    @allure.title("Создание заказа без указания цвета")
    def test_create_order_no_color(self):
        order_data = generate_order_data()
        response = requests.post(f"{BASE_URL}{ORDER_ENDPOINT}", json=order_data)
        
        assert response.status_code == 201
        assert "track" in response.json()