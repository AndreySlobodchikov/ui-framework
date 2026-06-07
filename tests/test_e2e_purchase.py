import pytest
import allure
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage

"""
    E2E сценарий:
    пользователь логинится,
    добавляет товар в корзину и проверяет его наличие
"""
@allure.feature("Корзина")
@allure.story("Добавление товара в корзину")
@pytest.mark.e2e
def test_user_can_add_item_to_cart(browser):
    # создаём Page Object'
    login = LoginPage(browser)
    inventory = InventoryPage(browser)
    cart = CartPage(browser)
    with allure.step("Открываем страницу логина"):
        login.open()
    with allure.step("Выполняем авторизацию пользователя"):
        login.login(
            "standard_user",
            "secret_sauce"
        )
    with allure.step("Добавляем товар в корзину"):
        inventory.add_backpack()
    with allure.step("Переходим в корзину"):
        inventory.open_cart()
    with allure.step("Проверяем товары в корзине"):
        items = cart.get_items()
    with allure.step("Проверка: товар присутствует в корзине"):
        assert "Sauce Labs Backpack" in items