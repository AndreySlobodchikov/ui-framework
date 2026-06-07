import pytest
import allure
from pages.login_page import LoginPage

"""
    Проверка ошибки при неверных данных авторизации
"""
@allure.feature("Авторизация")
@allure.story("Негативный сценарий логина")
@pytest.mark.login
@pytest.mark.smoke
def test_invalid_login(browser):
    login_page = LoginPage(browser)
    with allure.step("Открываем страницу логина"):
        login_page.open()
    with allure.step("Пытаемся войти с некорректным паролем"):
        login_page.login(
            "standard_user",
            "wrong_password"
        )
    with allure.step("Получаем текст ошибки"):
        error_text = login_page.get_error_message()
    with allure.step("Проверяем сообщение об ошибке"):
        assert "Username and password do not match" in error_text