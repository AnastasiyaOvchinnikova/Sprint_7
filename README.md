# Sprint_7 — API-тесты для сервиса «Яндекс.Самокат»

## Описание
Автотесты для API учебного сервиса «Яндекс.Самокат». Проверяют:

- Создание курьера
- Логин курьера
- Создание заказа
- Получение списка заказов

## Технологии
- Python 3.14
- Pytest
- Requests
- Allure
- Faker

## Установка и запуск
1. Клонировать репозиторий
2. Установить зависимости: pip install -r requirements.txt
3. Запустить тесты: pytest tests/ -v
4. Сгенерировать Allure-отчёт: pytest tests/ --alluredir=allure_results && allure serve allure_results

Результаты
Тесты проходят успешно (15 тестов).
* Один тест падает из-за бага учебного сервера:
Тест: test_login_missing_field_fails[password]
Ожидаемый код: 400 Bad Request
Фактический код: 504 Gateway Timeout