from selenium.webdriver.common.by import By
from pages.base_page import BasePage

# Page Object страницы авторизации
class LoginPage(BasePage):
    # URL страницы логина
    URL = "https://www.saucedemo.com"
    # Локаторы элементов формы логина
    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    LOGIN_BTN = (By.ID, "login-button")
    # Локатор сообщения об ошибке авторизации
    ERROR = (By.CSS_SELECTOR, "[data-test='error']")
    # Открывает страницу логина
    def open(self):
        self.open_url()
    # Явный переход на страницу логина через BasePage
    def open_url(self):
        self.driver.get(self.URL)
    # Выполняет авторизацию пользователя
    def login(self, username: str, password: str):
        self.type(self.USERNAME, username)
        self.type(self.PASSWORD, password)
        self.click(self.LOGIN_BTN)
    # Получает текст ошибки при неуспешной авторизации
    def get_error_message(self):
        return self.wait_visible(self.ERROR).text