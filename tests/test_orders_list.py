import allure
import requests
from data import BASE_URL, ORDERS_LIST_ENDPOINT


@allure.feature("Список заказов")
class TestOrdersList:

    @allure.title("В тело ответа возвращается список заказов")
    def test_orders_list_returns_list(self):
        response = requests.get(f"{BASE_URL}{ORDERS_LIST_ENDPOINT}")
        
        assert response.status_code == 200
        assert isinstance(response.json(), dict)
        assert "orders" in response.json()
        assert isinstance(response.json()["orders"], list)