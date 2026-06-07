# UI Automation Framework
Фреймворк для автоматизированного тестирования веб-приложений с использованием Selenium WebDriver и Pytest.
## Стек технологий
Python, Selenium WebDriver, Pytest, Page Object Model (POM), Allure Report.
## Структура проекта
pages/ - Page Object модели страниц  
base_page.py - базовые методы работы со страницами  
login_page.py - страница авторизации  
inventory_page.py - каталог товаров  
cart_page.py - корзина

tests/ - тесты  
test_login.py - тесты авторизации  
test_e2e_purchase.py - E2E сценарий  

conftest.py - фикстура браузера

pytest.ini - конфигурация pytest  

requirements.txt - зависимости
## Реализованные сценарии
- Авторизация пользователя (позитивный и негативный сценарий)
- Добавление товара в корзину
- Проверка содержимого корзины (E2E сценарий)
## Установка и запуск
Установка зависимостей:
pip install -r requirements.txt

Запуск всех тестов: pytest

Запуск по категориям:

pytest -m login

pytest -m e2e

pytest -m smoke


## Allure отчет

Генерация:
pytest --alluredir=allure-results

Просмотр:
allure serve allure-results