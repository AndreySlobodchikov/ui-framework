from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Базовый класс для всех Page Object
class BasePage:
    # WebDriver, передаётся из фикстуры pytest
    def __init__(self, driver):
        self.driver = driver
    # Открывает страницу по URL
    def open(self, url: str):
        self.driver.get(url)
    # Находит один элемент
    def find(self, locator):
        return self.driver.find_element(*locator)
    # Находит список элементов
    def finds(self, locator):
        return self.driver.find_elements(*locator)
    # Кликает по элементу
    def click(self, locator):
        self.find(locator).click()
    # Ввод текста в поле
    def type(self, locator, text: str):
        element = self.find(locator)
        element.clear()
        element.send_keys(text)
    # Ожидание появления элемента на странице
    def wait_visible(self, locator, timeout: int = 10):
        return WebDriverWait(
            self.driver,
            timeout
        ).until(
            EC.visibility_of_element_located(locator)
        )