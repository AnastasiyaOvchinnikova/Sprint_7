import pytest
import requests
from helpers import generate_courier_data
from data import BASE_URL, COURIER_ENDPOINT, LOGIN_ENDPOINT


@pytest.fixture
def create_courier_and_return_data():
    """Фикстура создаёт курьера и возвращает его данные + id"""
    courier_data = generate_courier_data()
    
    create_response = requests.post(
        f"{BASE_URL}{COURIER_ENDPOINT}",
        json=courier_data
    )
    
    courier_id = None
    if create_response.status_code == 201:
        login_response = requests.post(
            f"{BASE_URL}{LOGIN_ENDPOINT}",
            json={"login": courier_data["login"], "password": courier_data["password"]}
        )
        if login_response.status_code == 200:
            courier_id = login_response.json().get("id")
    
    yield courier_data, courier_id
    
    if courier_id:
        requests.delete(f"{BASE_URL}{COURIER_ENDPOINT}/{courier_id}")